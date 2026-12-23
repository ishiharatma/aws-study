---
title: "【SAP-C03対応】ゼロから目指す AWS 勉強完全ガイド 2027年度版" # 記事のタイトル
type: "tech" # tech: 技術記事 / idea: アイデア記事
topics: ["aws", "study"]
published: false
emoji: '🔰'
---
# AWS 勉強完全ガイド 2027年度版<!-- omit in toc -->

## ☘️ はじめに<!-- omit in toc -->

本ページは、AWS に関する個人の勉強および勉強会で使用することを目的に、AWS ドキュメントなどを参照し作成しておりますが、記載の誤り等が含まれる場合がございます。

最新の情報については、AWS 公式ドキュメントをご参照ください。記載内容は 2026 年 12 月時点のものです。

## 👀 Contents<!-- omit in toc -->

- [このガイドのゴール](#このガイドのゴール)
- [学習ロードマップ](#学習ロードマップ)
- [第1段階 基礎](#第1段階-基礎)
- [第2段階 アソシエイト（SAA）](#第2段階-アソシエイトsaa)
- [第3段階 プロフェッショナル（SAP）](#第3段階-プロフェッショナルsap)
- [SAP-C03 の出題分野と学習箇所](#sap-c03-の出題分野と学習箇所)
- [学習教材](#学習教材)
- [最新情報のキャッチアップ](#最新情報のキャッチアップ)
- [受験する認定と順番](#受験する認定と順番)
- [2026年までの教材を使うときの注意](#2026年までの教材を使うときの注意)
- [📖 まとめ](#-まとめ)

## このガイドのゴール

<!-- Duration: 00:01:00 -->

AWS をこれから学ぶ方が、AWS Certified Solutions Architect - Professional（SAP）の受験レベルに到達するまでの学習順をまとめたものです。上から順番に進めると、後の分野で必要になる知識を先に学べるように並べています。

SAP は 2026 年 11 月 17 日から新しい試験（SAP-C03）に切り替わりました。このガイドは SAP-C03 の試験ガイドに合わせています。

途中で止めても構いません。第1段階だけでも AWS の主要な構成を読めるようになり、第2段階まで進めば Solutions Architect - Associate（SAA）の受験準備に入れます。

## 学習ロードマップ

<!-- Duration: 00:02:00 -->

[![roadmap](/images/aws-study-guide/roadmap-2027.png)](https://ishiharatma.github.io/aws-study/roadmap/)

[ブラウザで開くロードマップ](https://ishiharatma.github.io/aws-study/roadmap/)では、各分野の項目から解説記事や公式ページを開き、学習済みの項目を記録できます。記録は使用しているブラウザに保存されます。

2025 年版の図からは、次の考え方で順番を見直しました。

- IAM とネットワークを先頭に移動。EC2 も RDS も、VPC と IAM ロールを知らないと構成を理解できないため
- サーバーレスとアプリケーション統合をひとつの分野に統合。Lambda は SQS や EventBridge と組み合わせて学ぶ方が使いどころをつかみやすいため
- Direct Connect や Transit Gateway などの大規模ネットワークを、基本のネットワークから分離して第3段階へ移動

## 第1段階 基礎

<!-- Duration: 00:05:00 -->

最初に AWS アカウントを作り、MFA と IAM を設定してから手を動かします。次に VPC の中へ EC2 と RDS を置き、ELB で公開する 3 層構成を自分で作れるようになることが、この段階の到達点です。

| 順 | 分野 | 学ぶ項目 |
| ---: | --- | --- |
| 1 | クラウドとAWSの基礎 | [クラウド（クラウドサービス）とは？](https://aws.amazon.com/jp/what-is-cloud-computing/)、[AWSとは](https://aws.amazon.com/jp/what-is-aws/)、[クラウドコンピューティングの6つの長所](https://docs.aws.amazon.com/ja_jp/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html)、[AWSのクラウドが選ばれる10の理由](https://aws.amazon.com/jp/aws-ten-reasons/)、[グローバルインフラストラクチャ](https://aws.amazon.com/jp/about-aws/global-infrastructure/)、[責任共有モデル](https://aws.amazon.com/jp/compliance/shared-responsibility-model/)、[Well-Architected Framework](https://aws.amazon.com/jp/architecture/well-architected/)、[AWSクラウド導入フレームワーク（CAF）](https://aws.amazon.com/jp/cloud-adoption-framework/)、3層アーキテクチャとは、[タグ戦略](https://docs.aws.amazon.com/ja_jp/whitepapers/latest/tagging-best-practices/tagging-best-practices.html)、[コスト最適化の考え方](https://aws.amazon.com/jp/aws-cost-management/cost-optimization/)、[用語集](https://docs.aws.amazon.com/ja_jp/glossary/latest/reference/glos-chap.html)、[AWSマンガ](https://aws.amazon.com/jp/campaigns/manga/series/) |
| 2 | アカウントとIAM | [アカウント作成後の初期設定](https://ishiharatma.github.io/aws-study/aws-account-Initial-setting/index.html)、[MFA](https://docs.aws.amazon.com/ja_jp/IAM/latest/UserGuide/id_credentials_mfa.html)、[AWS IAM](https://ishiharatma.github.io/aws-study/iam-overview/index.html)、[AWS IAM Identity Center](https://ishiharatma.github.io/aws-study/iam-identity-center-overview/index.html)、[AWS CLI](https://aws.amazon.com/jp/cli/)、[AWS CloudShell](https://aws.amazon.com/jp/cloudshell/) |
| 3 | ネットワークとコンテンツ配信 | [Amazon VPC](https://ishiharatma.github.io/aws-study/vpc-overview/index.html)、[Elastic Load Balancing（ELB）](https://ishiharatma.github.io/aws-study/elb-overview/index.html)、[Amazon Route 53](https://ishiharatma.github.io/aws-study/route53-overview/index.html)、[Amazon CloudFront](https://ishiharatma.github.io/aws-study/cloudfront-overview/index.html) |
| 4 | コンピューティング | [Amazon EC2](https://ishiharatma.github.io/aws-study/ec2-overview/index.html)、[Amazon EC2 Auto Scaling](https://aws.amazon.com/jp/ec2/autoscaling/)、[Amazon EC2 スポットインスタンス](https://aws.amazon.com/jp/ec2/spot/)、[Application Auto Scaling](https://docs.aws.amazon.com/ja_jp/autoscaling/application/userguide/what-is-application-auto-scaling.html)、[AWS Elastic Beanstalk](https://aws.amazon.com/jp/elasticbeanstalk/) |
| 5 | ストレージ | [Amazon S3 / S3 Glacier](https://ishiharatma.github.io/aws-study/s3-overview/index.html)、[Amazon EBS](https://ishiharatma.github.io/aws-study/ebs-overview/index.html)、[Amazon EFS](https://ishiharatma.github.io/aws-study/efs-overview/index.html)、[Amazon FSx](https://ishiharatma.github.io/aws-study/fsx-overview/index.html) |
| 6 | データベース | [Amazon RDS](https://ishiharatma.github.io/aws-study/rds-overview/index.html)、[Amazon Aurora](https://ishiharatma.github.io/aws-study/aurora-overview/index.html)、[Amazon DynamoDB](https://ishiharatma.github.io/aws-study/dynamodb-overview/index.html)、[Amazon ElastiCache](https://ishiharatma.github.io/aws-study/elasticache-overview/index.html)、[Amazon MemoryDB](https://aws.amazon.com/jp/memorydb/)、[Amazon DocumentDB](https://aws.amazon.com/jp/documentdb/)、[Amazon Neptune](https://aws.amazon.com/jp/neptune/)、[Amazon Keyspaces](https://aws.amazon.com/jp/keyspaces/)、[Amazon Timestream](https://aws.amazon.com/jp/timestream/) |

Lightsail と AWS Batch は、必要になったときに学べば十分です。Lightsail は SAP-C03 の出題対象外と明記されており、AWS Batch は対象サービス一覧に載っていません。

### 無料利用枠の変更に注意

新規アカウントの無料利用枠は、2025 年 7 月にクレジット制へ変わりました。サインアップ時に 100 USD 分、指定されたアクティビティの完了で最大 100 USD 分のクレジットを受け取れます。

無料プランは、6 か月が経過するかクレジットを使い切ると終了します。終了後 90 日以内に有料プランへ移行しないと、データは削除されます。古い教材にある「12 か月無料」を前提にせず、[プランの説明](https://docs.aws.amazon.com/ja_jp/awsaccountbilling/latest/aboutv2/free-tier-plans.html)を確認してから始めてください。

## 第2段階 アソシエイト（SAA）

<!-- Duration: 00:05:00 -->

第1段階で作った 3 層構成を、マネージドサービスで作り替えていく段階です。監視、暗号化、デプロイの自動化もここで加えます。

| 順 | 分野 | 学ぶ項目 |
| ---: | --- | --- |
| 7 | サーバーレスとアプリケーション統合 | [AWS Lambda](https://ishiharatma.github.io/aws-study/lambda-overview/index.html)、[Amazon API Gateway](https://ishiharatma.github.io/aws-study/apigw-overview/index.html)、[Amazon SQS](https://ishiharatma.github.io/aws-study/sqs-overview/index.html)、[Amazon SNS](https://ishiharatma.github.io/aws-study/sns-overview/index.html)、[Amazon EventBridge](https://ishiharatma.github.io/aws-study/eventbridge-overview/index.html)、[AWS Step Functions](https://ishiharatma.github.io/aws-study/stepfunctions-overview/index.html)、[Amazon MQ](https://aws.amazon.com/jp/amazon-mq/) |
| 8 | コンテナ | [コンテナの基礎](https://ishiharatma.github.io/aws-study/container-overview/index.html)、[Amazon ECR](https://aws.amazon.com/jp/ecr/)、[Amazon ECS](https://ishiharatma.github.io/aws-study/ecs-overview/index.html)、[AWS Fargate](https://aws.amazon.com/jp/fargate/)、[Amazon EKS](https://ishiharatma.github.io/aws-study/ecs-vs-eks/index.html) |
| 9 | 監視と運用 | [Amazon CloudWatch](https://ishiharatma.github.io/aws-study/cloudwatch-overview/index.html)、[AWS CloudTrail](https://ishiharatma.github.io/aws-study/cloudtrail-overview/index.html)、[AWS Config](https://aws.amazon.com/jp/config/)、[AWS Systems Manager](https://ishiharatma.github.io/aws-study/ssm-overview/index.html)、[AWS X-Ray](https://aws.amazon.com/cloudwatch/features/application-observability-apm/)、[AWS Distro for OpenTelemetry](https://aws.amazon.com/jp/otel/)、[AWS Trusted Advisor](https://aws.amazon.com/jp/premiumsupport/technology/trusted-advisor/)、[Service Quotas](https://docs.aws.amazon.com/ja_jp/servicequotas/latest/userguide/intro.html) |
| 10 | セキュリティ | [AWS KMS](https://ishiharatma.github.io/aws-study/kms-overview/index.html)、[AWS Secrets Manager](https://ishiharatma.github.io/aws-study/secretsmanager-overview/index.html)、[AWS Certificate Manager（ACM）](https://ishiharatma.github.io/aws-study/acm-overview/index.html)、[Amazon Cognito](https://ishiharatma.github.io/aws-study/cognito-overview/index.html)、[AWS WAF](https://ishiharatma.github.io/aws-study/waf-and-shield-overview/index.html)、[AWS Shield](https://ishiharatma.github.io/aws-study/waf-and-shield-overview/index.html)、[Amazon GuardDuty](https://ishiharatma.github.io/aws-study/guardduty-overview/index.html)、[AWS Security Hub](https://ishiharatma.github.io/aws-study/securityhub-overview/index.html)、[Amazon Inspector](https://aws.amazon.com/jp/inspector/)、[AWS CloudHSM](https://aws.amazon.com/jp/cloudhsm/)、[AWS Artifact](https://aws.amazon.com/jp/artifact/) |
| 11 | IaCとCI/CD | [AWS CloudFormation](https://ishiharatma.github.io/aws-study/cfn-overview/index.html)、[AWS CDK](https://ishiharatma.github.io/aws-study/cdk-overview/index.html)、[AWS CodeCommit](https://ishiharatma.github.io/aws-study/codexx-overview/index.html)、[AWS CodeBuild](https://ishiharatma.github.io/aws-study/codexx-overview/index.html)、[AWS CodeDeploy](https://ishiharatma.github.io/aws-study/codexx-overview/index.html)、[AWS CodePipeline](https://ishiharatma.github.io/aws-study/codexx-overview/index.html)、[AWS SDK](https://builder.aws.com/build/tools) |
| 12 | 分析 | [Amazon Athena](https://ishiharatma.github.io/aws-study/athena-overview/index.html)、[AWS Glue](https://ishiharatma.github.io/aws-study/glue-overview/index.html)、[Amazon Kinesis Data Streams](https://ishiharatma.github.io/aws-study/kinesisdatastreams-overview/index.html)、[Amazon Data Firehose](https://aws.amazon.com/jp/firehose/)、[Amazon Redshift](https://ishiharatma.github.io/aws-study/redshift-overview/index.html)、[AWS Lake Formation](https://aws.amazon.com/jp/lake-formation/)、[Amazon EMR](https://aws.amazon.com/jp/emr/)、[Amazon MSK](https://aws.amazon.com/jp/msk/)、[Amazon OpenSearch Service](https://aws.amazon.com/jp/opensearch-service/)、[AWS Clean Rooms](https://aws.amazon.com/jp/clean-rooms/)、[Amazon QuickSight](https://aws.amazon.com/quick/quicksight/) |

SAA の配点は、セキュアなアーキテクチャの設計が 30 % で最も高くなっています。残りは弾力性 26 %、高パフォーマンス 24 %、コスト 20 % です。サービスの機能を覚えたら、[SAA-C03 の試験ガイド](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html)で出題範囲と照らし合わせましょう。

コンテナは、ECS と Fargate で 1 つアプリケーションを動かしてから EKS に進みます。分析は、S3 に置いたデータを Glue でカタログ化し、Athena で検索するところから始めると、残りのサービスの役割を整理しやすくなります。

## 第3段階 プロフェッショナル（SAP）

<!-- Duration: 00:08:00 -->

SAP では、複数アカウント、オンプレミスとの接続、移行、災害対策といった組織規模の設計が問われます。個々のサービスを知っていることを前提に、要件に対して複数の構成を比べ、選んだ理由を説明できることが目標です。

| 順 | 分野 | 学ぶ項目 |
| ---: | --- | --- |
| 13 | マルチアカウント統制 | [AWS Organizations](https://ishiharatma.github.io/aws-study/organizations-overview/index.html)、[サービスコントロールポリシー（SCP）](https://docs.aws.amazon.com/ja_jp/organizations/latest/userguide/orgs_manage_policies_scps.html)、[リソースコントロールポリシー（RCP）](https://docs.aws.amazon.com/ja_jp/organizations/latest/userguide/orgs_manage_policies_rcps.html)、[クロスアカウントのIAM設計](https://ishiharatma.github.io/aws-study/iam-multi-account/index.html)、[AWS Control Tower](https://aws.amazon.com/jp/controltower/)、[AWS Resource Access Manager（RAM）](https://aws.amazon.com/jp/ram/)、[CloudFormation StackSets](https://docs.aws.amazon.com/ja_jp/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)、[IAM Access Analyzer](https://docs.aws.amazon.com/ja_jp/IAM/latest/UserGuide/what-is-access-analyzer.html)、[Amazon Security Lake](https://aws.amazon.com/jp/security-lake/)、[AWS Directory Service](https://aws.amazon.com/jp/directoryservice/)、[AWS Verified Access](https://aws.amazon.com/jp/verified-access/)、[Amazon Verified Permissions](https://aws.amazon.com/jp/verified-permissions/) |
| 14 | コスト管理と購入オプション | [AWS Cost Explorer](https://ishiharatma.github.io/aws-study/cost-explorer-overview/index.html)、[AWS Budgets](https://aws.amazon.com/jp/aws-cost-management/aws-budgets/)、[AWS Cost and Usage Report](https://docs.aws.amazon.com/ja_jp/cur/latest/userguide/what-is-cur.html)、[AWS Cost Categories](https://aws.amazon.com/jp/aws-cost-management/aws-cost-categories/)、[AWS Cost Anomaly Detection](https://aws.amazon.com/jp/aws-cost-management/aws-cost-anomaly-detection/)、[Savings Plans](https://aws.amazon.com/jp/savingsplans/)、[リザーブドインスタンス](https://aws.amazon.com/jp/ec2/pricing/reserved-instances/)、[AWS Compute Optimizer](https://aws.amazon.com/jp/compute-optimizer/) |
| 15 | 大規模・ハイブリッドネットワーク | [AWS Transit Gateway](https://ishiharatma.github.io/aws-study/transitgw-overview/index.html)、[AWS PrivateLink](https://aws.amazon.com/jp/privatelink/)、[AWS VPN](https://aws.amazon.com/jp/vpn/)、[AWS Direct Connect](https://ishiharatma.github.io/aws-study/directconnect-overview/index.html)、[ハイブリッドDNS（Route 53 Resolver）](https://docs.aws.amazon.com/ja_jp/Route53/latest/DeveloperGuide/resolver.html)、[AWS Network Firewall](https://aws.amazon.com/jp/network-firewall/)、[AWS Global Accelerator](https://aws.amazon.com/jp/global-accelerator/)、[AWS Cloud WAN](https://aws.amazon.com/jp/cloud-wan/)、[Amazon VPC Lattice](https://ishiharatma.github.io/aws-study/vpc-lattice-overview/index.html)、[VPC IPAM](https://docs.aws.amazon.com/ja_jp/vpc/latest/ipam/what-it-is-ipam.html)、[IPv6 / デュアルスタック移行](https://docs.aws.amazon.com/ja_jp/vpc/latest/userguide/vpc-migrate-ipv6.html)、[AWS Outposts / Local Zones](https://aws.amazon.com/jp/outposts/) |
| 16 | 移行とモダナイゼーション | [移行戦略（7R）](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html)、[AWS Transform](https://aws.amazon.com/jp/transform/)、[AWS Transform MGN](https://aws.amazon.com/jp/application-migration-service/)、[AWS Database Migration Service（DMS）](https://ishiharatma.github.io/aws-study/dms-overview/index.html)、[AWS Schema Conversion Tool（SCT）](https://aws.amazon.com/jp/dms/features/)、[AWS DataSync](https://aws.amazon.com/jp/datasync/)、[AWS Storage Gateway](https://aws.amazon.com/jp/storagegateway/)、[AWS Transfer Family](https://aws.amazon.com/jp/aws-transfer-family/)、[AWS Data Transfer Terminal](https://docs.aws.amazon.com/ja_jp/datatransferterminal/latest/userguide/what-is-dtt.html)、[Amazon AppFlow](https://aws.amazon.com/jp/appflow/) |
| 17 | 事業継続と災害対策 | [DR戦略（RTOとRPO）](https://docs.aws.amazon.com/ja_jp/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)、[AWS Backup](https://ishiharatma.github.io/aws-study/backup-overview/index.html)、[AWS Elastic Disaster Recovery](https://aws.amazon.com/jp/disaster-recovery/)、[Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/ja_jp/ebs/latest/userguide/snapshot-lifecycle.html)、[S3 Object Lock](https://docs.aws.amazon.com/ja_jp/AmazonS3/latest/userguide/object-lock.html)、[Amazon Application Recovery Controller](https://aws.amazon.com/jp/application-recovery-controller/)、[AWS Resilience Hub](https://aws.amazon.com/jp/resilience-hub/)、[AWS Fault Injection Service](https://aws.amazon.com/jp/fis/) |
| 18 | 生成AIと機械学習 | [Amazon Bedrock](https://ishiharatma.github.io/aws-study/bedrock-apigw-tried-it/index.html)、[Bedrock Knowledge Bases（RAG）](https://aws.amazon.com/jp/bedrock/knowledge-bases/)、[Bedrock Guardrails](https://aws.amazon.com/jp/bedrock/guardrails/)、[Bedrock AgentCore](https://aws.amazon.com/jp/bedrock/agentcore/)、[Amazon SageMaker AI](https://ishiharatma.github.io/aws-study/sagemaker-overview/index.html) |

### マルチアカウント統制を最初に学ぶ理由

コスト配分、ネットワークの共有、バックアップの一元管理は、いずれも AWS Organizations の組織構造を前提に設計します。SCP は IAM ユーザーやロールに許可できる権限の上限を、RCP はリソース側に許可できる権限の上限を定めるものです。どちらも権限を与えるものではない点が、つまずきやすいところです。

OU の分け方は [Organizing Your AWS Environment Using Multiple Accounts](https://docs.aws.amazon.com/ja_jp/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html) にまとまっています。

### ネットワークは構成の比較で覚える

VPC ピアリング、Transit Gateway、PrivateLink は、どれも VPC 間の通信に使えます。接続する VPC の数、CIDR の重複の有無、公開したい範囲がネットワーク全体か特定のサービスだけかを比べると、選択の基準がはっきりします。Direct Connect と VPN を組み合わせた冗長化や、Route 53 Resolver によるオンプレミスとの名前解決も出題範囲です。

AWS ホワイトペーパー > [スケーラブルで安全なマルチ VPC AWS ネットワークインフラストラクチャの構築](https://docs.aws.amazon.com/ja_jp/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/welcome.html)

### 災害対策は RTO と RPO から選ぶ

DR 戦略には、バックアップと復元、パイロットライト、ウォームスタンバイ、マルチサイト（アクティブ/アクティブ）の 4 つがあります。後ろに挙げたものほど復旧は速く、費用は高くなります。問題文の RTO と RPO を満たす中で、費用の低い構成を選ぶ練習をしましょう。

### 生成 AI は組み込み方と統制が範囲

SAP-C03 では、Amazon Bedrock を使った RAG やエージェントの構成、ガードレールなどの統制が加わりました。一方、モデルの学習やファインチューニング、データサイエンスは対象外です。機械学習の理論より、アクセス制御、呼び出しログ、費用の設計を優先して学びます。

## SAP-C03 の出題分野と学習箇所

<!-- Duration: 00:02:00 -->

配点の高い分野 1 と分野 2 で全体の半分を占めます。

| 出題分野 | 配点 | 主に対応する学習分野 |
| --- | ---: | --- |
| 1. クラウド向けのアーキテクチャの設計と実装 | 25 % | 3〜8、12、15、18 |
| 2. セキュリティ、コンプライアンス、ガバナンス | 25 % | 2、10、13、18 |
| 3. コストを抑えたアーキテクチャの設計 | 15 % | 4〜6、14 |
| 4. 回復力、移行、事業継続 | 15 % | 16、17 |
| 5. 運用上の優秀性と自動化 | 20 % | 9、11 |

分野名は英語の試験ガイドを訳したものです。対象サービスと各分野のスキルは [SAP-C03 の試験ガイド](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html)で確認できます。

## 学習教材

<!-- Duration: 00:03:00 -->

### 動画と資料

[AWS クラウドサービス活用資料集](https://aws.amazon.com/jp/events/aws-event-resource/)から、AWS Black Belt Online Seminar の動画と資料を探せます。サービスごとの資料は[サービス別資料のページ](https://aws.amazon.com/jp/events/aws-event-resource/archive/)にまとまっています。

[AWS Skill Builder](https://skillbuilder.aws/) は公式のオンライン学習サイトです。最初の 1 本を選ぶなら、クラウドの基本を扱う AWS Cloud Practitioner Essentials が向いています。短時間で全体像を聞きたい場合は [AWSome Day Online](https://aws.amazon.com/jp/events/awsome-day/awsome-day-online/) もあります。

### ハンズオン

- [AWS Hands-on for Beginners](https://pages.awscloud.com/event_JAPAN_Ondemand_Hands-on-for-Beginners-1st-Step_LP.html) は、アカウント作成と IAM から始められます
- [ハンズオンチュートリアル](https://aws.amazon.com/jp/getting-started/hands-on/)は、作りたいものから選ぶ場合に使います
- [AWS 日本語ハンズオン](https://aws-samples.github.io/jp-contents-hub/)には、ハンズオンやワークショップがカテゴリごとに集められています

ハンズオンで作成したリソースは、終わったら削除してください。NAT ゲートウェイやロードバランサーは、通信がなくても起動している時間で課金されます。

### 設計を学ぶ資料

第2段階の途中から [AWS Well-Architected Framework](https://docs.aws.amazon.com/ja_jp/wellarchitected/latest/framework/welcome.html) を読み始め、第3段階では [AWS 規範ガイダンスのパターン集](https://docs.aws.amazon.com/ja_jp/prescriptive-guidance/latest/patterns/welcome.html)で実際の構成例を確認します。構成と費用を一緒に見たいときは[目的別クラウド構成と料金試算例](https://aws.amazon.com/jp/cdp/)、構成図を描くときは[アーキテクチャアイコン](https://aws.amazon.com/jp/architecture/icons/)が役立ちます。

### 困ったとき

[よくある質問](https://aws.amazon.com/jp/faqs/)と [AWS ナレッジセンター](https://repost.aws/ja/knowledge-center)を先に確認します。サポートへ問い合わせる場合は、[技術的なお問い合わせに関するガイドライン](https://aws.amazon.com/jp/premiumsupport/tech-support-guidelines/)に沿って情報を整理しましょう。

## 最新情報のキャッチアップ

<!-- Duration: 00:01:00 -->

日々の更新は [AWS の最新情報](https://aws.amazon.com/jp/new/)に掲載されます。すべてを追うのは大変なので、まずは [週刊 AWS](https://aws.amazon.com/jp/blogs/news/tag/%E9%80%B1%E5%88%8Aaws/) で主な更新を押さえるとよいでしょう。日本語の技術記事は [builders.flash](https://aws.amazon.com/jp/builders-flash/) と [Amazon Web Services ブログ](https://aws.amazon.com/jp/blogs/news/)で読めます。

年次イベントの [AWS Summit Japan](https://aws.amazon.com/jp/events/summits/japan/) は、2026 年は 6 月 25 日と 26 日に幕張メッセで開催されました。2027 年の日程は公式ページで確認してください。

## 受験する認定と順番

<!-- Duration: 00:02:00 -->

このガイドの順路で受験するのは次の 3 つです。Cloud Practitioner は省略して SAA から受験しても構いません。

| 認定 | 受験の目安 | 時間 | 問題数 | 合格点 | 受験料 |
| --- | --- | ---: | ---: | ---: | ---: |
| [Cloud Practitioner（CLF）](https://aws.amazon.com/jp/certification/certified-cloud-practitioner/) | 第1段階の後 | 90 分 | 65 問 | 700 | 100 USD |
| [Solutions Architect - Associate（SAA）](https://aws.amazon.com/jp/certification/certified-solutions-architect-associate/) | 第2段階の後 | 130 分 | 65 問 | 720 | 150 USD |
| [Solutions Architect - Professional（SAP）](https://aws.amazon.com/jp/certification/certified-solutions-architect-professional/) | 第3段階の後 | 180 分 | 75 問 | 750 | 300 USD |

合格点は 1,000 点満点のスコアです。認定の有効期間は 3 年間で、期限までに[再認定](https://aws.amazon.com/jp/certification/recertification/)を受けます。SAP の公式ページでは、AWS でのソリューション設計と実装について 2 年以上の経験が推奨されています。

その他の認定は[AWS 認定ガイド](https://ishiharatma.github.io/aws-study/aws-certified/index.html)で紹介しています。Advanced Networking - Specialty は 2026 年 12 月 31 日に廃止されるため、2027 年度の目標には選べません。

## 2026年までの教材を使うときの注意

<!-- Duration: 00:02:00 -->

SAP-C02 向けの問題集は、サービスの理解を確かめる用途なら使えます。ただし分野の区切りと配点が変わっているため、模擬試験の得点を SAP-C03 の合否の目安にはできません。

サービス側の変更にも注意が必要です。

| 教材に出てくるサービス | 現在の状況 | 学ぶ対象 |
| --- | --- | --- |
| AWS CodeStar | 提供終了 | CodePipeline など個別のサービス |
| AWS Cloud9 | 新規受付を停止 | AWS CloudShell、手元の IDE |
| AWS Migration Hub、Application Discovery Service | 新規受付を停止 | AWS Transform |
| AWS Application Migration Service | 名称変更 | AWS Transform MGN |
| Amazon QuickSight | Amazon Quick Suite へ統合 | Quick Suite の BI 機能 |
| AWS App Runner | 新規受付を停止 | Amazon ECS と AWS Fargate |

AWS CodeCommit は 2024 年に新規受付をいったん停止しましたが、2025 年 11 月に[一般提供へ復帰](https://aws.amazon.com/jp/blogs/news/aws-codecommit-returns-to-general-availability)しました。「CodeCommit は使えない」と書かれた記事は、この復帰より前のものです。

受付を停止したサービスの一覧は、AWS ドキュメント > [Services in Maintenance](https://docs.aws.amazon.com/general/latest/gr/maintenance_services.html) で確認できます。

## 📖 まとめ

最初の一歩は、AWS アカウントを作って MFA を設定することです。[アカウント作成後にやること](https://ishiharatma.github.io/aws-study/aws-account-Initial-setting/index.html)を済ませたら、[ロードマップ](https://ishiharatma.github.io/aws-study/roadmap/)の順に VPC、EC2 と進めてください。
