---
title: "AWS CDK で AWS FIS の実験をコード化し、8 つの構成で障害を注入して分かったこと"
emoji: "🧪"
type: "tech"
topics: ["aws", "cdk", "fis", "chaosengineering", "typescript"]
published: true
---
# AWS CDK で AWS FIS の実験をコード化し、8 つの構成で障害を注入して分かったこと<!-- omit in toc -->

![icon](/images/icons/64/Arch_AWS-Cloud-Development-Kit_64.png)

## ☘️ はじめに<!-- omit in toc -->

AWS Fault Injection Service（FIS）の実験テンプレートを AWS CDK で書き、ECS、Lambda、EC2 Auto Scaling、Step Functions、RDS など 8 つの構成に障害を注入しました。

この記事の結論は次の 3 点です。

- FIS のアクション ID は `aws fis list-actions` で確認してから指定します。それらしい名前でも実在しないことがあります
- Lambda や ECS タスクへの障害注入は、FIS 側の設定だけではできません。拡張レイヤーやサイドカーなど、アプリケーション側の準備を CDK で一緒に定義します
- 実験が「成功」しても、確認すべき挙動が起きたとは限りません。何が起きれば合格なのかを、シナリオごとに先に決めておきます

コードは [AWS CDK Reference Architectures](https://ishiharatma.github.io/aws-cdk-reference-architectures/) の `fis-arch-*` ワークスペースで公開しています。

## 👀 Contents<!-- omit in toc -->

- [実装した 8 つの構成](#実装した-8-つの構成)
- [CDK のスタック構成](#cdk-のスタック構成)
- [実験テンプレートを CDK で書く](#実験テンプレートを-cdk-で書く)
- [アクション ID は list-actions で確認する](#アクション-id-は-list-actions-で確認する)
- [Lambda への障害注入には拡張レイヤーが要る](#lambda-への障害注入には拡張レイヤーが要る)
- [ECS タスクへの障害注入には SSM エージェントのサイドカーが要る](#ecs-タスクへの障害注入には-ssm-エージェントのサイドカーが要る)
- [停止条件のアラーム](#停止条件のアラーム)
- [実験の成功と検証の成功は別物](#実験の成功と検証の成功は別物)
- [AZ を遮断したときの Auto Scaling の挙動](#az-を遮断したときの-auto-scaling-の挙動)
- [RDS フェイルオーバーの停止時間](#rds-フェイルオーバーの停止時間)
- [FIS の料金](#fis-の料金)
- [📖 まとめ](#-まとめ)

## 実装した 8 つの構成

構成ごとに起きると困る障害を考えて注入内容を決め、ワークスペースも構成ごとに分けました。

| ワークスペース | 構成 | 主な障害注入 |
| --- | --- | --- |
| `fis-arch-a-ecs-aurora` | CloudFront + 内部 ALB + ECS Fargate + Aurora | ECS タスクのネットワーク遮断・CPU 負荷、Aurora フェイルオーバー |
| `fis-arch-b-apigw-lambda` | CloudFront + API Gateway + Lambda + DynamoDB | Lambda の呼び出しエラー・遅延・HTTP 応答の差し替え |
| `fis-arch-c-ec2-asg-rds` | CloudFront + 内部 ALB + EC2 Auto Scaling + Aurora | インスタンス終了、CPU 負荷 |
| `fis-arch-d-sqs-lambda` | SQS + Lambda + DynamoDB | コンシューマーの停止、処理遅延、DLQ への退避 |
| `fis-arch-f-stepfunctions-saga` | Step Functions（Saga）+ Lambda + DynamoDB | 各ステップの失敗と補償トランザクション |
| `fis-arch-g-multiaz-network` | NLB + EC2 Auto Scaling + Aurora | AZ 間通信の遮断、AZ 全体の遮断 |
| `fis-arch-h-zonal-shift` | 上の `fis-arch-g-multiaz-network` に ARC ゾーンシフトを追加 | AZ 全体の遮断とゾーンシフト |
| `fis-arch-i-rds-multiaz` | RDS マルチ AZ DB インスタンス / DB クラスター | フェイルオーバー時のクライアント側の停止時間 |

8 構成とも `ap-northeast-1` に実際にデプロイし、シナリオを実行してから削除しました。

## CDK のスタック構成

各ワークスペースは 1 つの Stage に 3 つのスタックを配置しました。

| スタック | 中身 |
| --- | --- |
| BaseStack | VPC、DynamoDB、Aurora などの土台 |
| AppStack | ALB、Lambda、ECS など、障害を受ける側のアプリケーション |
| FisStack | FIS の IAM ロール、停止条件のアラーム、実験テンプレート |

FIS の実験を別スタックに切り出したのは、実験テンプレートだけを作り直したり、実験が終わったら FisStack だけを消したりできるようにするためです。

```ts
const fisStack = new FisStack(this, pascalCase(`${pj}Fis`), {
  ...stackProps,
  stackName: `${pj}-${env}-b-fis`,
  project: pj,
  environment: env,
  apiFunction: appStack.apiFunction,
  fisConfigBucket: appStack.fisConfigBucket,
  alarmEmail: props.params.alarmEmail,
});
```

## 実験テンプレートを CDK で書く

実験テンプレートは `aws-cdk-lib/aws-fis` の `CfnExperimentTemplate`（L1）で書きました。

以下は、API Gateway + Lambda の構成で、Lambda の呼び出しを 5 分間すべて失敗させる実験の例です。

```ts
new fis.CfnExperimentTemplate(this, 'ScenarioB1InvocationError', {
  description: '[B-1] Lambda Invocation Error — hard outage (5 min)',
  roleArn: fisRole.roleArn,
  stopConditions: [
    { source: 'aws:cloudwatch:alarm', value: lambdaErrorAlarm.alarmArn },
  ],
  targets: {
    ApiFunction: {
      resourceType: 'aws:lambda:function',
      resourceArns: [fnArn],
      selectionMode: 'ALL',
    },
  },
  actions: {
    InjectInvocationError: {
      actionId: 'aws:lambda:invocation-error',
      parameters: {
        duration: 'PT5M',
        invocationPercentage: '100',
        preventExecution: 'true',
      },
      targets: { Functions: 'ApiFunction' },
    },
  },
  logConfiguration: {
    cloudWatchLogsConfiguration: { LogGroupArn: fisLogGroup.logGroupArn },
    logSchemaVersion: 2,
  },
});
```

`cloudWatchLogsConfiguration` は型が `any` のため、CDK がキー名を PascalCase に変換しません。中のキーは `LogGroupArn` のように CloudFormation のプロパティ名で書きます（[AWS::FIS::ExperimentTemplate CloudWatchLogsConfiguration](https://docs.aws.amazon.com/ja_jp/AWSCloudFormation/latest/TemplateReference/aws-properties-fis-experimenttemplate-cloudwatchlogsconfiguration.html)）。`logGroupArn` と書いても TypeScript のエラーにはなりません。

EC2 を対象にするときは、Auto Scaling でインスタンスが入れ替わっても使えるよう、インスタンス ID ではなくタグを指定します。FIS ロールの IAM ポリシーにも同じタグの条件（`aws:ResourceTag/<キー>`）を付けておくと、テンプレートの対象を誤っても、タグの付いていないインスタンスには影響しません。

## アクション ID は list-actions で確認する

最初の実装では、Lambda の予約同時実行数を 0 にして関数を止めるつもりで `aws:lambda:put-function-concurrent-executions` というアクションを指定しました。しかし、このアクションは存在しませんでした。

存在しないアクション ID を指定すると、CloudFormation のデプロイは `Invalid actionId ... 404` で失敗します。どこが違うのかはエラーに出ません。リージョンごとに使えるアクションを一覧で確認してから ID を指定します。

```sh
aws fis list-actions --region ap-northeast-1 \
  --query 'actions[?starts_with(id, `aws:lambda`)].id'
```

```json
[
  "aws:lambda:invocation-add-delay",
  "aws:lambda:invocation-error",
  "aws:lambda:invocation-http-integration-response"
]
```

ほかにも次の誤りがありました。

| 誤 | 正 |
| --- | --- |
| `aws:ecs:network-blackhole-port` | `aws:ecs:task-network-blackhole-port` |
| `aws:fis:inject-api-internal-error` で `service: dynamodb` | `dynamodb` と `sqs` は指定できない（「The service parameter value is not supported for the action」で拒否される） |
| ECS タスクの対象を `cluster.clusterArn` のフィルターで指定 | 対象が 0 件になる。`parameters: { cluster, service }` で指定する |

## Lambda への障害注入には拡張レイヤーが要る

`aws:lambda:invocation-*` のアクションは関数に付けた AWS FIS Lambda 拡張を通して障害を注入します。FIS は障害の設定を S3 に書き込み、拡張がその設定を S3 から読み込む仕組みです。そのため、関数のコードを変更する必要がありません。

CDK では拡張レイヤーの ARN をパブリック SSM パラメータから取り、環境変数を 3 つ設定します。

```ts
const fisExtensionLayerArn = ssm.StringParameter.valueForStringParameter(
  this,
  '/aws/service/fis/lambda-extension/AWS-FIS-extension-x86_64/1.x.x',
);

this.apiFunction = new lambda.Function(this, 'ApiFunction', {
  runtime: lambda.Runtime.PYTHON_3_13,
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, '../../lambda/api-handler')),
  layers: [
    lambda.LayerVersion.fromLayerVersionArn(this, 'FisExtensionLayer', fisExtensionLayerArn),
  ],
  environment: {
    AWS_LAMBDA_EXEC_WRAPPER: '/opt/aws-fis/bootstrap',
    AWS_FIS_CONFIGURATION_LOCATION: `arn:aws:s3:::${this.fisConfigBucket.bucketName}/FisConfigs/`,
    AWS_FIS_POLL_MAX_WAIT_MILLISECONDS: '2000',
  },
  timeout: cdk.Duration.seconds(29),
});
```

設定を受け渡す S3 バケットも AppStack で作ります。FIS ロールには `FisConfigs/` プレフィックスへの `s3:PutObject` と `s3:DeleteObject` を、関数の実行ロールには `s3:ListBucket` と `s3:GetObject` を付けます。

拡張は設定をポーリングで読み込むため、実験を開始してもすぐには障害が注入されません。SQS + Lambda の構成でコンシューマーの Lambda を停止させた実験では、実験開始から約 90 秒後に拡張のログに `found active faults` が出て、そこから呼び出しが失敗し始めました。開始直後の CloudWatch メトリクスだけを見て「障害が注入されていない」と判断しないよう、拡張のログで状態を確認します。

`preventExecution` の値によって、確認できる挙動が変わります。

| 値 | 動作 | 確認事項 |
| --- | --- | --- |
| `true` | ハンドラを実行せずにエラーを返す | 関数が完全に止まったときの呼び出し元の挙動 |
| `false` | ハンドラを実行したあとにエラーを返す | DynamoDB への書き込みなどが済んだあとに失敗扱いになり、再試行で二重に実行されたときの冪等性 |

FIS には Step Functions を直接対象にするアクションがありません。そこで Step Functions の Saga 構成では、注文処理の 3 つの関数（在庫の確保、決済、注文の確定）に拡張を付け、Lambda を失敗させてステートマシンの Retry と Catch を実行させました。最後のステップである注文の確定を失敗させた実験では、決済の返金、在庫の解放の順に補償処理が実行され、そのあとステートマシンの実行が `FAILED` になることを確認できました。

## ECS タスクへの障害注入には SSM エージェントのサイドカーが要る

`aws:ecs:task-network-blackhole-port` などの ECS タスク向けアクションは、SSM ドキュメントを通して実行されます。そのため、タスクを SSM のマネージドインスタンスとして登録しておく必要があり、CDK のタスク定義に次の準備を入れました。

- `amazon-ssm-agent` のサイドカーコンテナと、それが使うマネージドインスタンス用の IAM ロール
- タスク定義の `enableFaultInjection: true` と `pidMode: 'task'`（Fargate では `pidMode` を使うために `runtimePlatform` の明示も必要）
- ネットワーク系のアクションのパラメータに `useEcsFaultInjectionEndpoints: 'true'`

ECS Exec は無効にしました。ECS Exec が起動する SSM エージェントと、サイドカーの SSM エージェントが競合するためです。

## 停止条件のアラーム

ECS + Aurora の構成では当初、DB の接続数が 0 以下になったら実験を止めるアラームも停止条件に入れました。ところがデモのアプリケーションは DB に接続しないため、このアラームは常に `ALARM` のままでした。FIS は、停止条件のアラームが 1 つでも `ALARM` だと実験を開始しません。その結果、DB 接続とは関係のない Aurora のフェイルオーバー実験まで開始できなくなりました。

停止条件は本当に止めたい状況を表すアラームだけに絞ります。この構成では、すべてのシナリオの停止条件を ALB の 5xx エラーのアラームにそろえました。

閾値にも注意が要ります。API Gateway + Lambda の構成のシナリオはわざと Lambda のエラーを起こすので、エラー数のアラームの閾値を低くすると、注入した障害で実験が止まってしまいます。そこで閾値は 1 分間に 100 件以上としました。

## 実験の成功と検証の成功は別物

FIS の実験が最後まで完了しても、確認したかった挙動が起きたとは限りません。また、何も起きないことが期待どおりの結果になるシナリオもあります。

EC2 Auto Scaling の構成では、CPU 負荷をかけてスケールアウトするかを確認しようとしました。実験は最後まで完了し、CPU 使用率も 100% のまま推移しました。しかし、インスタンスは増えませんでした。Auto Scaling グループにスケーリングポリシーを設定していなかったためです。FIS の実験は成功しましたが、スケールアウトの確認はできていませんでした。

NLB + EC2 Auto Scaling のマルチ AZ 構成では、AZ 1 のサブネットから他の AZ への通信だけを遮断しました。デモのアプリケーション（nginx）は他の AZ に依存していないため、インスタンスは最後まで `healthy` のままでした。このシナリオでは、何も起きないことが期待どおりの結果です。これで、AZ 間に隠れた依存がないことを確認できました。

どちらの例も、「何が起きれば合格か」をシナリオを作る時点で決めておかないと、結果を正しく判断できません。各ワークスペースの README には、シナリオごとに期待する挙動を記載しました。

## AZ を遮断したときの Auto Scaling の挙動

`aws:network:disrupt-connectivity` は、対象のサブネットに一時的なネットワーク ACL を割り当てて通信を遮断するアクションです。`scope` によって遮断の範囲が変わります。

| `scope` | 遮断する通信 | 用途 |
| --- | --- | --- |
| `availability-zone` | VPC 内で、他の AZ との間の通信だけ | AZ 間の隠れた依存を探す |
| `all` | サブネットへの全通信（ロードバランサーのヘルスチェックも含む） | AZ 全体の障害を模す |

同じマルチ AZ 構成で、`scope: all` で AZ 1 を遮断したシナリオでは、AZ 1 のインスタンスがヘルスチェックに失敗し、Auto Scaling がそのインスタンスを入れ替えました。ところが、代わりのインスタンスも同じ AZ 1 に起動し、遮断が続く間はやはりヘルスチェックに失敗し続けました。Auto Scaling が別の AZ を選ぶのは、インスタンスの起動に失敗したときだけでした。

同じ構成の Auto Scaling グループに ARC ゾーンシフトの設定を加えた構成も別に用意しました。

```ts
availabilityZoneImpairmentPolicy: {
  zonalShiftEnabled: true,
  impairedZoneHealthCheckBehavior: 'ReplaceUnhealthy',
},
```

同じ遮断を、ゾーンシフトを開始した場合と、していない場合で比べました。

| 条件 | 代わりのインスタンスの起動先 |
| --- | --- |
| ゾーンシフトなし | AZ 1（遮断中の AZ） |
| ゾーンシフトあり（`ReplaceUnhealthy`） | AZ 2 |

ゾーンシフトを有効にする設定は、上の `availabilityZoneImpairmentPolicy` で CDK に書けます（[Auto Scaling グループのゾーンシフト](https://docs.aws.amazon.com/ja_jp/autoscaling/ec2/userguide/ec2-auto-scaling-zonal-shift.html)）。一方、ゾーンシフトの開始は、運用者がコンソールか CLI の `start-zonal-shift` で AZ を指定して行います（[ゾーンシフトの開始、更新またはキャンセル](https://docs.aws.amazon.com/ja_jp/r53recovery/latest/dg/arc-zonal-shift.start-cancel.html)）。`--away-from` には AZ 名ではなく AZ ID（`apne1-az4` など）を渡します。AZ 名と AZ ID の対応はアカウントごとに異なるため、`describe-availability-zones` で確認してから指定します。

```sh
# AZ 名と AZ ID の対応を確認する
aws ec2 describe-availability-zones --region ap-northeast-1 \
  --query 'AvailabilityZones[].[ZoneName,ZoneId]' --output table

# 遮断した AZ の AZ ID を指定してゾーンシフトを開始する
aws arc-zonal-shift start-zonal-shift --region ap-northeast-1 \
  --resource-identifier <Auto Scaling グループの ARN> \
  --away-from apne1-az4 \
  --expires-in 1h \
  --comment "FIS AZ isolation test"

# 実験が終わったらゾーンシフトを取り消す
aws arc-zonal-shift cancel-zonal-shift --region ap-northeast-1 \
  --zonal-shift-id <start-zonal-shift の出力の zonalShiftId>
```

## RDS フェイルオーバーの停止時間

RDS の構成では、フェイルオーバー中にクライアントから 1 秒ごとに新しく接続し、接続できなかった時間を測りました。マルチ AZ DB インスタンスの強制フェイルオーバーで 14 秒、マルチ AZ DB クラスターのフェイルオーバーで 13 秒でした。いずれも、負荷の少ない小さな DB で 1 回ずつ測った値です。停止時間は負荷やインスタンスサイズで変わるため、設計に使う値は、本番に近い負荷とサイズの環境で測り直します。

## FIS の料金

FIS の料金は、アクションの実行時間 1 分あたり $0.10 です。SQS + Lambda の構成で DLQ への退避を確認する実験は、コンシューマーの Lambda を 20 分間停止させるため、このアクションだけで約 $2 かかります。

費用の大半は、障害を受ける側の Aurora、NAT ゲートウェイ、ALB などです。

## 📖 まとめ

FIS の実験テンプレートを CDK で書くと、障害を受けるアプリケーションと実験をまとめてデプロイし、検証が終わったら一緒に消せます。一方で、アクション ID の誤りや、拡張レイヤー・サイドカーのようなアプリケーション側の準備の漏れは、デプロイや実験を実行するまで分かりません。CDK のテストとあわせて、実際の環境で一度実行しておくことをおすすめします。

参考資料は次のとおりです。

- [AWS FIS のアクションリファレンス](https://docs.aws.amazon.com/ja_jp/fis/latest/userguide/fis-actions-reference.html)
- [AWS::FIS::ExperimentTemplate CloudWatchLogsConfiguration（CloudFormation リファレンス）](https://docs.aws.amazon.com/ja_jp/AWSCloudFormation/latest/TemplateReference/aws-properties-fis-experimenttemplate-cloudwatchlogsconfiguration.html)
- [AWS Lambda 関数で AWS FIS アクションを使用する](https://docs.aws.amazon.com/ja_jp/fis/latest/userguide/use-lambda-actions.html)
- [Amazon ECS タスクのアクションを使用する](https://docs.aws.amazon.com/ja_jp/fis/latest/userguide/ecs-task-actions.html)
- [Auto Scaling グループのゾーンシフト](https://docs.aws.amazon.com/ja_jp/autoscaling/ec2/userguide/ec2-auto-scaling-zonal-shift.html)
- [ゾーンシフトの開始、更新またはキャンセル](https://docs.aws.amazon.com/ja_jp/r53recovery/latest/dg/arc-zonal-shift.start-cancel.html)
- [AWS FIS の料金](https://aws.amazon.com/jp/fis/pricing/)
- [AWS CDK Reference Architectures](https://ishiharatma.github.io/aws-cdk-reference-architectures/)
