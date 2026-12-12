# Fargate Spot を混在させた ECS サービスのタスク配分と AZ リバランシングを計測する<!-- omit in toc -->

![icon](/images/icons/64/Arch_Amazon-Elastic-Container-Service_64.png) ![icon](/images/icons/64/Arch_AWS-Fargate_64.png)

## ☘️ はじめに<!-- omit in toc -->

Amazon ECS のキャパシティプロバイダー戦略を使うと、1 つのサービスで FARGATE（オンデマンド）と FARGATE_SPOT を混在させられます。`base` と `weight` の意味はドキュメントで解説されています。しかし、何タスク目でオンデマンドが増えるのか、タスクが AZ にどう配置されるのか、AZ 間の偏りが AZ リバランシングでいつ解消されるのかを、数値で示した情報はほとんど見つかりませんでした。

そこで、ap-northeast-1 に AWS CDK で検証用のサービスを作り、タスク数を 1 つずつ変えながら配分と配置を記録しました。また、1 つの AZ のサブネットの IP アドレスを使い切り、その AZ にタスクを配置できない状態でのスケジューラーの挙動も確認しました。結論は次のとおりです。

- 配分は `base + round((希望数 − base) × FARGATE の weight / weight 合計)` で決まります。端数がちょうど 0.5 のときは FARGATE に割り当てられます
- AZ への分散と AZ リバランシングはキャパシティプロバイダーごとに行われます。一方、スケールインは AZ ごとの合計を見るため、Spot が 1 つの AZ からなくなることがあります
- AZ リバランシングは、サービスが定常状態（steady state）になってから約 15 分後に始まり、約 90 秒で完了します
- AZ リバランシングの既定値はドキュメント間で記述が食い違っています。`maximumPercent=100` のサービスは、警告なしで無効になります

検証に使ったコードは [ecs-fargate-spot-capacity-provider](https://github.com/ishiharatma/aws-cdk-reference-architectures/tree/main/infrastructure/workspaces/ecs-fargate-spot-capacity-provider) で公開しています。

## 👀 Contents<!-- omit in toc -->

- [検証環境](#検証環境)
- [1. base と weight でタスクはどう増えるか](#1-base-と-weight-でタスクはどう増えるか)
- [2. 配分を決めている式](#2-配分を決めている式)
- [3. AZ への配置はプロバイダーごとに分散される](#3-az-への配置はプロバイダーごとに分散される)
- [4. スケールインで Spot が 1 つの AZ からなくなる](#4-スケールインで-spot-が-1-つの-az-からなくなる)
- [5. AZ リバランシングは約 15 分後に始まる](#5-az-リバランシングは約-15-分後に始まる)
- [6. AZ リバランシングの既定値はドキュメントで食い違っている](#6-az-リバランシングの既定値はドキュメントで食い違っている)
- [7. AZ 障害を模擬したときのスケジューラーの挙動](#7-az-障害を模擬したときのスケジューラーの挙動)
- [8. タスク停止時のドレインと Spot 中断の違い](#8-タスク停止時のドレインと-spot-中断の違い)
- [9. cdk destroy が失敗する](#9-cdk-destroy-が失敗する)
- [📖 まとめ](#-まとめ)

## 検証環境

| 項目 | 値 |
| --- | --- |
| リージョン | ap-northeast-1（1a / 1c / 1d の 3 AZ） |
| サービスの戦略 | `FARGATE base 2, weight 1` + `FARGATE_SPOT weight 3`、希望タスク数 6 |
| 配分検証用の戦略 | `FARGATE base 1, weight 1` + `FARGATE_SPOT weight k`（k = 3 / 6 / 11） |
| ロードバランサー | ALB（登録解除の遅延 30 秒） |
| AZ リバランシング | `ENABLED`（明示的に指定）、`maxHealthyPercent` 200 |
| タスク | 0.25 vCPU / 0.5 GB、X86_64（Fargate Spot は ARM64 に非対応） |
| 実施日 | 2026-10-28、aws-cdk-lib 2.273.0 |

特に断りのない数値は 1 回の計測結果です。

## 1. base と weight でタスクはどう増えるか

一時的なクラスターに `FARGATE base 1, weight 1` + `FARGATE_SPOT weight k` のサービスを作りました。希望タスク数を 3 から 14 まで 1 つずつ増やし、プロバイダーごとのタスク数を記録しました。

![weight 6 と weight 11 のタスク配分](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig1-split-bars.ja.png?raw=true)

weight 6 では、オンデマンドのタスクは 5 タスク目と 12 タスク目で 1 つずつ増え、それ以外はすべて Spot が増えました。weight 11 では、7 タスク目で 1 つ増えたあと、14 タスクまでオンデマンドは増えませんでした。

実測値は次のとおりです（オンデマンド / Spot）。

| 希望数 | 3 | 4 | 5 | 6 | 7 | 8〜11 | 12 | 13 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `1:3` | 2/1 | 2/2 | 2/3 | 2/4 | | | | | |
| `1:6` | 1/2 | 1/3 | 2/3 | 2/4 | 2/5 | 2/6〜9 | 3/9 | 3/10 | 3/11 |
| `1:11` | 1/2 | 1/3 | 1/4 | 1/5 | 2/5 | 2/6〜9 | 2/10 | 2/11 | 2/12 |

## 2. 配分を決めている式

24 点の実測値は、すべて次の式で再現できました。

```text
オンデマンドのタスク数 = base + round((希望数 − base) × FARGATE の weight / weight 合計)
※ 端数がちょうど 0.5 のときは、戦略の先頭に指定したプロバイダー（FARGATE）に割り当てられる
```

base を引いた残りを weight の比で按分し、四捨五入した値になっています。最大剰余法（整数部分を割り当てたあと、端数の大きい順に 1 つずつ割り当てる方法）で計算しても同じ結果になります。検証用のコードでは、この最大剰余法で `splitByStrategy()` を実装し、CDK の synth 時に配分を計算しました。

![比例配分の値と実際のタスク数](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig2-formula.ja.png?raw=true)

破線が比例配分の値、青い階段が四捨五入した実際のタスク数です。階段は、破線が 1.5、2.5 を超えた位置で上がります。そのため、最初にオンデマンドが増えるのは base から weight 合計の半分（3.5 タスク分）進んだところで、その後は weight 合計（7 タスク）ごとです。Spot の weight を k とすると、最初に増えるのは `base + ceil((k + 1) / 2)` タスク目、その後は `k + 1` タスクごとです。

weight では「20 タスクまでは Spot だけで増やす」のような閾値は表現できません。閾値が必要な場合は、FARGATE の weight を 0 にして、必要に応じて base を変更します。

## 3. AZ への配置はプロバイダーごとに分散される

次に、`FARGATE base 2, weight 1` + `FARGATE_SPOT weight 3` のサービスで、タスクが AZ にどう配置されるかを確認しました。希望数 6 では FARGATE 3 + FARGATE_SPOT 3 に分かれ、各 AZ に FARGATE と SPOT が 1 つずつ配置されました。

ドキュメントには「キャパシティプロバイダーに Fargate と Fargate Spot の両方が含まれている場合、分散動作はキャパシティプロバイダーごとに独立している」と書かれており、実際の配置もそのとおりでした。

AWS ドキュメント > [アベイラビリティーゾーン間での Amazon ECS サービスの調整](https://docs.aws.amazon.com/ja_jp/AmazonECS/latest/developerguide/service-rebalancing.html)

![希望数 6 と 9 の AZ 配置](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig3-az-per-provider.ja.png?raw=true)

希望数を 9 にすると、FARGATE 4 + FARGATE_SPOT 5 に分かれます（base を除いた 7 タスクを 1:3 で分けると 1.75 / 5.25 で、四捨五入して 2 / 5）。4 タスクを 3 AZ に分けると 2/1/1、5 タスクなら 2/1/2 で、プロバイダーごとに見ると差は 1 以内です。しかし合計すると 4/2/3 となり、AZ 間で 2 タスクの差がつきます。

合計まで均等になるのは、各プロバイダーのタスク数がどちらも AZ 数の倍数のときだけです。3 AZ の場合、6（3 + 3）は均等になり、9（4 + 5）は均等になりません。

これは冗長性の設計にも影響します。`FARGATE 1 + FARGATE_SPOT 1` の 2 タスク構成では、2 つのタスクが同じ AZ に配置されることがあります。Spot が使える間だけ 2 AZ を保てればよいなら `FARGATE_SPOT` を 2 タスクに、Spot が枯渇しても 2 AZ を保ちたいなら `FARGATE base 2` にします。

検証用のコードでは、base と weight から各プロバイダーのタスク数を計算し、AZ 数の倍数でなければ synth 時に警告を出すようにしました。

```ts
// ECS spreads (and rebalances) each capacity provider on its own, so the total per AZ is only
// even when every provider's task count is a multiple of the AZ count.
const split = splitByStrategy(p.capacityProviderStrategies, p.desiredCount);
const uneven = Object.entries(split).filter(([, n]) => n % props.azCount !== 0);
if (uneven.length > 0) {
  cdk.Annotations.of(this).addWarningV2(
    'fgspot:uneven-az-split',
    `desiredCount ${p.desiredCount} splits into ${uneven.map(([cp, n]) => `${cp}=${n}`).join(', ')}, ` +
      `not a multiple of ${props.azCount} AZs: the tasks per AZ can stay uneven even with AZ rebalancing`,
  );
}
```

## 4. スケールインで Spot が 1 つの AZ からなくなる

希望数 9（1a=4 / 1c=2 / 1d=3）から 6 にスケールインすると、停止された 3 タスクはすべて 1a のタスクでした。

![スケールインと AZ リバランシング](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig4-scale-in.ja.png?raw=true)

FARGATE は 4 → 3 で 1/1/1 になりました。SPOT は、5 → 3 で減る 2 タスクがどちらも 1a から選ばれ、0/1/2 になりました。合計は 1/2/3 です。スケールインでは、プロバイダーごとの分散ではなく AZ ごとの合計タスク数を見て、最も多い AZ からタスクを停止していると考えられます。同じ手順を 2 回実行し、2 回とも SPOT は 0/1/2 になりました。

ただし、別の試行で 3/2/4（FARGATE 1/1/2、SPOT 2/1/2）から始まったときは、スケールイン直後に 2/2/2 になりました。スケールインで偏るかどうかは、開始時の配置で決まります。

この SPOT 0/1/2 の偏りは、図の ③ のとおり、約 15 分後に AZ リバランシングで解消されました。

## 5. AZ リバランシングは約 15 分後に始まる

スケールイン後の偏り（合計 1/2/3）が解消されるまでのサービスイベントは次のとおりです。

| 時刻（UTC） | サービスイベント |
| --- | --- |
| 14:24:19 | `has reached a steady state.` |
| 14:39:26 | `is not AZ balanced with 1 tasks in ap-northeast-1a, 2 tasks in ap-northeast-1c, 3 tasks in ap-northeast-1d. AZ Rebalancing in progress.` |
| 14:39:26 | `has started 1 tasks in ap-northeast-1a to AZ Rebalance` |
| 14:40:43 | `has stopped 1 running tasks`（1d のタスク。新しいタスクがヘルスチェックを通過したあと） |
| 14:40:52 | `is AZ balanced with 2 tasks in ap-northeast-1a, 2 tasks in ap-northeast-1c, 2 tasks in ap-northeast-1d.` |

![AZ リバランシングまでの時間](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig5-rebalance-timeline.ja.png?raw=true)

2 回計測し、定常状態から偏りの検出までが 15 分 07 秒と 15 分 27 秒、そこから均等になるまでが 86 秒と 88 秒でした。タスクの少ない AZ に新しいタスクを起動し、ヘルスチェックを通過してから多い AZ のタスクを停止する、という順で 1 タスクずつ移動します。

> ⚠️ 最初の試行では 3 分半ほどしか観察せず、「AZ リバランシングが実行されない」と判断しかけました。偏りを作って確認するときは、15 分以上待つ前提で計画します。

### 合計が偏っていても解消されないケース

3 章の希望数 9（合計 4/2/3）の状態では、30 分観察しても AZ リバランシングは実行されませんでした（2 回とも同じ結果）。

| 状態 | AZ ごとの合計 | FARGATE | FARGATE_SPOT | リバランシング |
| --- | --- | --- | --- | --- |
| スケールイン後（希望数 6） | 1/2/3 | 1/1/1 | 0/1/2 | 約 15 分後に実行（2 回） |
| スケールアウト後（希望数 9） | 4/2/3 | 2/1/1 | 2/1/2 | 30 分観察しても実行されず（2 回） |

![AZ リバランシングが実行される偏りと実行されない偏り](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig7-rebalance-judgement.ja.png?raw=true)

AZ リバランシングもプロバイダーごとに判定されます。4/2/3 は、FARGATE も SPOT もそれぞれ差が 1 以内なので、均等とみなされます。一方、イベントメッセージには合計のタスク数が表示されるため、メッセージだけでは解消されない理由が分かりません。

偏りが解消されたかどうかは、AZ × プロバイダーの組み合わせでタスク数を数えて確認します。AZ リバランシングで停止されたタスクの `stoppedReason` には、次の文字列が入ります。EventBridge でタスクの状態変更イベントを CloudWatch Logs に送っておくと、AZ リバランシングで移動したタスク数をあとから数えられます。

```text
Availability-zone rebalancing initiated by (deployment ecs-svc/...)
```

## 6. AZ リバランシングの既定値はドキュメントで食い違っている

| ドキュメント | 記述 |
| --- | --- |
| CloudFormation / API リファレンス、リバランシングのガイド | 作成時に未指定なら `ENABLED`。更新時は現在の値を維持 |
| リバランシングのガイド | 2025 年 9 月 5 日以降、対象となるすべてのサービスで有効化 |
| サービス定義パラメータのページ | 新しいサービスの既定値は `DISABLED` |

そこで、パラメータを指定せずに `aws ecs create-service` を実行して確認しました。

| サービス | `availabilityZoneRebalancing` |
| --- | --- |
| 起動タイプ `FARGATE` | `ENABLED` |
| 戦略 `FARGATE_SPOT weight 1` | `ENABLED` |
| 起動タイプ `FARGATE`、`maximumPercent=100` | `DISABLED`（エラーも警告もなし） |
| 1 つ目のサービスをパラメータなしで `update-service` | `ENABLED` のまま |

AZ リバランシングは新しいタスクを先に起動するため、`maximumPercent` が 100 では実行できません。そのため、この設定のサービスは `DISABLED` で作成されました。

AWS CDK の `FargateService` は、`availabilityZoneRebalancing` を指定しないと、このプロパティをテンプレートに出力しません。JSDoc の `@default ENABLED` は ECS サービス側の既定値を指しており、CDK が値を書き込むわけではありません。CDK が検証するのは、`ENABLED` と `maxHealthyPercent: 100` の組み合わせ、および Classic Load Balancer との組み合わせだけです。

確実に有効にするには、`ENABLED` を明示し、`maxHealthyPercent` を 100 より大きくします。

```ts
new ecs.FargateService(this, 'Service', {
  // ...
  availabilityZoneRebalancing: ecs.AvailabilityZoneRebalancing.ENABLED,
  maxHealthyPercent: 200,
});
```

既存のサービスの設定は、次のコマンドで確認できます。

```sh
aws ecs describe-services --cluster <cluster> --services <service> \
  --query 'services[].availabilityZoneRebalancing'
```

## 7. AZ 障害を模擬したときのスケジューラーの挙動

AZ 障害に近い状態を作るため、1 つの AZ（1c）のプライベートサブネットの空き IP アドレスを、一時的な ENI のセカンダリ IP ですべて使い切りました（1 つの ENI に 49 個、`/24` で ENI 5 つ）。この状態で 3 種類の操作を行うと、スケジューラーの挙動はそれぞれ異なりました。

| 操作 | 結果 |
| --- | --- |
| 既存サービスのスケールアウト（6 → 9） | 新しいタスクは他の AZ に配置された（52 秒で 1a=4 / 1c=2 / 1d=3） |
| IP アドレスを使い切った AZ のタスクを `StopTask` で停止 | 置き換えのタスクは同じ AZ への配置を約 9 秒間隔で 18 回試み、`InsufficientFreeAddressesInSubnet` で失敗し続けた |
| 新しいサービスを作成（希望数 6） | 20 分間 4 タスクのまま。1c に配置する予定の 2 タスクは他の AZ に回されず、再試行の間隔は約 5 分まで延びた |

![1 つの AZ の IP アドレスを使い切ったときのスケジューラーの挙動](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig8-full-az.ja.png?raw=true)

1c のタスクを停止すれば他の AZ に移ると考えていましたが、移りませんでした。停止中のタスクは、登録解除の遅延と `stopTimeout` が終わるまで ENI と IP アドレスを保持します。停止したタスクが IP アドレスを解放すると、同じ AZ で再試行していた置き換えのタスクがその IP アドレスを取得し、結局同じ AZ に配置されました。

新しいサービスの作成では、IP アドレスを解放したあとの次の再試行（2 分 38 秒後）で 2 タスクが配置され、183 秒後に 2/2/2 になりました。これは AZ リバランシングによるものではなく、保留されていた配置が成功した結果です。

既存サービスのスケールアウトは IP アドレスのない AZ を避けますが、置き換えと新規作成は同じ AZ への配置を試み続けます。AZ が使えなくなってもタスクは自動では他の AZ に移らないため、サブネットの IP アドレスには余裕を持たせておきます。

検証用コードの `test-spot.sh rebalance` で、この手順（サブネットを埋める → スケールアウト → IP アドレスを解放 → スケールイン → リバランシングを待つ）を自動化しました。

## 8. タスク停止時のドレインと Spot 中断の違い

最後に、ALB 配下のタスクを停止したときの流れを確認しました。登録解除の遅延は 30 秒、`stopTimeout` は 120 秒です。アプリケーションは、SIGTERM を受けてから 15 秒間リクエストを処理し続けたあと終了するように設定しました。毎秒約 4 リクエストを送りながら `StopTask` を実行しました。

| 経過 | イベント |
| --- | --- |
| +0.7 秒 | タスクが `DEACTIVATING` |
| +8.1 秒 | ターゲットが `draining` |
| +38.1 秒 | ターゲットが削除される |
| +54.1 秒 | タスクが `STOPPING`、+54.9 秒にアプリケーションが SIGTERM を受信 |
| +69.9 秒 | アプリケーションが終了 |
| +104.8 秒 | タスクが `STOPPED` |

553 件のリクエストは、すべてステータスコード 200 を返しました。

![StopTask と Spot 中断の時系列](https://github.com/ishiharatma/public-contents-images/blob/main/aws-ecs-fargate-spot-az-rebalancing/fig6-stop-timeline.ja.png?raw=true)

スケジューラーによる停止（`StopTask`、スケールイン、AZ リバランシング）では、ECS は ALB からの登録解除を待ってから SIGTERM を送ります。一方、Fargate Spot の中断では、2 分前の中断通知と同時に SIGTERM が届きます（停止コードは `TerminationNotice`）。この場合、処理中のリクエストを最後まで処理できるかどうかは、アプリケーション側のドレイン処理で決まります。登録解除の遅延とアプリケーションのドレイン時間の合計は、120 秒未満に収めます。

Spot 中断は任意に発生させられないため、検証期間中には観測できませんでした。図の下段はドキュメントに基づく想定です。

## 9. cdk destroy が失敗する

`new ecs.Cluster({ enableFargateCapacityProviders: true })` は `AWS::ECS::ClusterCapacityProviderAssociations` を生成します。しかし、`capacityProviderStrategies` を指定した `FargateService` には、このリソースへの `DependsOn` が付きません（aws-cdk-lib 2.273.0）。

そのため `cdk destroy` を実行すると、関連付けの削除がサービスの削除と並行して行われ、次のエラーで失敗しました。

```text
The specified capacity provider is in use and cannot be removed.
```

サービスにクラスターへの依存関係を追加すると解消します。

```ts
service.node.addDependency(cluster);
```

## 📖 まとめ

Fargate Spot を混在させるサービスでは、設計時に次の点を確認します。

| 確認すること | 理由 |
| --- | --- |
| 各プロバイダーのタスク数を AZ 数の倍数にする | 分散もリバランシングもプロバイダーごとなので、倍数でないと合計が偏ったまま残る |
| AZ の冗長性は FARGATE の base で確保する | `FARGATE 1 + FARGATE_SPOT 1` では同じ AZ に配置されることがある |
| `availabilityZoneRebalancing: ENABLED` を明示し、`maxHealthyPercent` を 100 より大きくする | 既定値の記述が食い違っており、100 では警告なしで無効になる |
| 偏りが 15 分ほど残る前提で base と AZ あたりの余力を決める | AZ リバランシングは定常状態から約 15 分後に始まる |
| サブネットの IP アドレスに余裕を持たせる | 置き換えのタスクは使えない AZ への配置を試み続ける |

weight の配分は単純な四捨五入で決まるので、何タスク目でオンデマンドが増えるかは事前に計算できます。AZ の偏りは、合計ではなく AZ × プロバイダーで数えないと、解消されない理由を見誤ります。筆者も当初は、IP アドレスを解放すれば 3/3/3 に戻ると考えて 30 分待ちましたが、何も起きませんでした。

参考資料は次のとおりです。

- [Fargate キャパシティープロバイダー](https://docs.aws.amazon.com/ja_jp/AmazonECS/latest/developerguide/fargate-capacity-providers.html)
- [アベイラビリティーゾーン間での Amazon ECS サービスの調整](https://docs.aws.amazon.com/ja_jp/AmazonECS/latest/developerguide/service-rebalancing.html)
- [AWS::ECS::Service](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-ecs-service.html)
