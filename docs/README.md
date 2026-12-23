# AWS 勉強会資料公開ページ<!-- omit in toc -->

<img src="https://github.com/ishiharatma/aws-study/blob/main/docs/banner2.png?raw=true" />

## Table of Contents<!-- omit in toc -->

- [勉強会資料](#勉強会資料)
  - [Basic](#basic)
  - [コンピューティング](#コンピューティング)
  - [データベース](#データベース)
  - [ネットワーキング](#ネットワーキング)
  - [ストレージ](#ストレージ)
  - [セキュリティ、アイデンティティ、コンプライアンス](#セキュリティアイデンティティコンプライアンス)
  - [コンテナ](#コンテナ)
  - [マネジメントとガバナンス](#マネジメントとガバナンス)
  - [アプリケーション統合](#アプリケーション統合)
  - [デベロッパーツール](#デベロッパーツール)
  - [移行とデータ転送](#移行とデータ転送)
  - [分析](#分析)
  - [その他](#その他)
- [AWS 認定資格勉強資料](#aws-認定資格勉強資料)

## はじめに<!-- omit in toc -->

本ページは、AWS に関する個人の勉強および、勉強会で使用した資料を公開しています。

AWS ドキュメントなどを参照し作成しておりますが、記載の誤り等が含まれる場合がございます。

最新の情報については、AWS 公式ドキュメントをご参照ください。

- 記載している人について ⇒[こちら](https://ishiharatma.github.io/resume/)

## 勉強会資料

### Basic

- <a href="./roadmap/index.html" target="_blank">AWS 学習ロードマップ</a>
- <a href="./aws-study-guide-2027/index.html#0" target="_blank">AWS 勉強完全ガイド 2027年度版</a>
- <a href="./aws-study-guide/index.html#0" target="_blank">AWS 勉強ガイド</a>
- <a href="./aws-account-Initial-setting/index.html#0" target="_blank">AWS アカウント作成後にやる n 個のこと！</a>

### コンピューティング

- <a href="./elb-overview/index.html#0" target="_blank">【初心者向け】ELB 入門！完全ガイド</a>
- <a href="./lambda-overview/index.html#0" target="_blank">【初心者向け】AWS Lambda 入門！完全ガイド</a>
- <a href="./lambda-event-vs-web-vs-microvms/index.html#0" target="_blank">AWS Lambda の 3 つの実行形態比較（Event / Web / MicroVMs）</a>
- <a href="./lambda-microvms-overview/index.html#0" target="_blank">【初心者向け】AWS Lambda MicroVMs 入門！完全ガイド</a>
- <a href="./lambda-web-adapter-overview/index.html#0" target="_blank">【初心者向け】AWS Lambda Web Adapter (LWA) 入門！完全ガイド</a>
- <a href="./lambda-durable-functions-overview/index.html#0" target="_blank">【初心者向け】AWS Lambda durable functions 入門！完全ガイド</a>
- AWS Elastic Beanstalk
- Amazon Lightsail
- AWS Batch
- <a href="./ec2-overview/index.html#0" target="_blank">【初心者向け】Amazon EC2 入門！完全ガイド</a>

### データベース

- <a href="./rds-aurora-overview/index.html#0" target="_blank">RDS と Aurora の比較</a>
- <a href="./rds-overview/index.html#0" target="_blank">【初心者向け】Amazon RDS 入門！完全ガイド</a>
- <a href="./aurora-overview/index.html#0" target="_blank">【初心者向け】Amazon Aurora 入門！完全ガイド</a>
- <a href="./aurora-backup-cost/index.html#0" target="_blank">Amazon Aurora のバックアップ課金を理解して保持期間を決める</a>
- <a href="./elasticache-overview/index.html#0" target="_blank">【初心者向け】Amazon ElastiCache 入門！完全ガイド</a>
- <a href="./dynamodb-overview/index.html#0" target="_blank">【初心者向け】Amazon DynamoDB 入門！完全ガイド</a>
- <a href="./redshift-overview/index.html#0" target="_blank">【初心者向け】Amazon Redshift 入門！完全ガイド</a>

### ネットワーキング

- <a href="./route53-overview/index.html#0" target="_blank">【初心者向け】Amazon Route 53 入門！完全ガイド</a>
- <a href="./cloudfront-overview/index.html#0" target="_blank">【初心者向け】Amazon CloudFront 入門！完全ガイド</a>
- <a href="./apigw-overview/index.html#0" target="_blank">【初心者向け】Amazon API Gateway 入門！完全ガイド</a>
- <a href="./directconnect-overview/index.html#0" target="_blank">【初心者向け】AWS Direct Connect 入門！完全ガイド</a>
- <a href="./transitgw-overview/index.html#0" target="_blank">【初心者向け】AWS Transit Gateway 入門！完全ガイド</a>
- AWS VPN
- AWS Global Accelerator
- AWS PrivateLink
- <a href="./vpc-overview/index.html#0" target="_blank">【初心者向け】Amazon VPC 入門！完全ガイド</a>
- <a href="./vpc-lattice-overview/index.html#0" target="_blank">【初心者向け】Amazon VPC Lattice 入門！完全ガイド</a>

### ストレージ

- <a href="./s3-overview/index.html#0" target="_blank">【初心者向け】Amazon S3 入門！完全ガイド</a>
- <a href="./ebs-overview/index.html#0" target="_blank">【初心者向け】Amazon EBS 入門！完全ガイド</a>
- <a href="./efs-overview/index.html#0" target="_blank">【初心者向け】Amazon EFS 入門！完全ガイド</a>
- <a href="./fsx-overview/index.html#0" target="_blank">【初心者向け】Amazon FSx 入門！完全ガイド</a>
- AWS Storage Gateway
- <a href="./backup-overview/index.html#0" target="_blank">AWS Backup 概要（基本と DR 戦略、PITR）</a>
- <a href="./backup-advanced/index.html#0" target="_blank">AWS Backup 応用（Organizations 連携と論理エアギャップボールト）</a>
- <a href="./backup-retention-design/index.html#0" target="_blank">AWS Backup の保持期間設計（法令の保存期間とランサムウェアの潜伏期間から考える）</a>

### セキュリティ、アイデンティティ、コンプライアンス

- <a href="./iam-overview/index.html#0" target="_blank">【初心者向け】AWS IAM 入門！完全ガイド</a>
- <a href="./iam-multi-account/index.html#0" target="_blank">【初心者向け】AWS IAM マルチアカウント管理入門！完全ガイド</a>
- <a href="./iam-identity-center-overview/index.html#0" target="_blank">【初心者向け】AWS IAM Identity Center 入門！完全ガイド</a>
- <a href="./kms-overview/index.html#0" target="_blank">【初心者向け】AWS KMS 入門！完全ガイド</a>
- <a href="./acm-overview/index.html#0" target="_blank">【初心者向け】AWS Certificate Manager 入門！完全ガイド</a>
- <a href="./waf-and-shield-overview/index.html#0" target="_blank">【初心者向け】AWS WAF & Shield 入門！完全ガイド</a>
- <a href="./guardduty-overview/index.html#0" target="_blank">【初心者向け】Amazon GuardDuty 入門！完全ガイド</a>
- <a href="./securityhub-overview/index.html#0" target="_blank">【初心者向け】AWS Security Hub 入門！完全ガイド</a>
- <a href="./secretsmanager-overview/index.html#0" target="_blank">【初心者向け】AWS Secrets Manager 入門！完全ガイド</a>
- <a href="./cognito-overview/index.html#0" target="_blank">【初心者向け】Amazon Cognito 入門！完全ガイド</a>

### コンテナ

- <a href="./container-overview/index.html#0" target="_blank">コンテナとは</a>
- <a href="./ecs-vs-eks/index.html#0" target="_blank">【初心者向け】Amazon ECS と EKS 入門！完全ガイド</a>
- <a href="./ecs-overview/index.html#0" target="_blank">【初心者向け】Amazon ECS 入門！完全ガイド</a>

### マネジメントとガバナンス

- <a href="./cloudwatch-overview/index.html#0" target="_blank">【初心者向け】Amazon CloudWatch 入門！完全ガイド</a>
- <a href="./cloudtrail-overview/index.html#0" target="_blank">【初心者向け】AWS CloudTrail 入門！完全ガイド</a>
- <a href="./ssm-overview/index.html#0" target="_blank">【初心者向け】AWS Systems Manager ① 入門！完全ガイド編</a>
- <a href="./ssm-nodes-overview/index.html#0" target="_blank">【初心者向け】AWS Systems Manager ② ノード管理機能編</a>
- <a href="./ssm-apps-overview/index.html#0" target="_blank">【初心者向け】AWS Systems Manager ③ アプリケーション管理機能編</a>
- <a href="./ssm-ops-overview/index.html#0" target="_blank">【初心者向け】AWS Systems Manager ④ 運用管理機能編</a>
- <a href="./ssm-changes-overview/index.html#0" target="_blank">【初心者向け】AWS Systems Manager ⑤ 変更管理機能編</a>
- <a href="./cfn-overview/index.html#0" target="_blank">【初心者向け】AWS CloudFormation 入門！完全ガイド</a>
- <a href="./cost-explorer-overview/index.html#0" target="_blank">【初心者向け】AWS Cost Explorer 入門！完全ガイド</a>
- <a href="./organizations-overview/index.html#0" target="_blank">【初心者向け】AWS Organizations 入門！完全ガイド</a>
- AWS Trusted Advisor
- AWS Config
- <a href="./team-overview/index.html#0" target="_blank">TEAM for AWS IAM Identity Center 導入ガイド ── 一時的な権限昇格管理の実践</a>

### アプリケーション統合

- <a href="./eventbridge-overview/index.html#0" target="_blank">【初心者向け】Amazon EventBridge 入門！完全ガイド</a>
- <a href="./sns-overview/index.html#0" target="_blank">【初心者向け】Amazon SNS 入門！完全ガイド</a>
- <a href="./sqs-overview/index.html#0" target="_blank">【初心者向け】Amazon SQS 入門！完全ガイド</a>
- <a href="./stepfunctions-overview/index.html#0" target="_blank">【初心者向け】AWS Step Functions 入門！完全ガイド</a>

### デベロッパーツール

- AWS CloudChell
- ~~AWS Cloud9~~
- <a href="./codexx-overview/index.html#0" target="_blank">【初心者向け】AWS Code 兄弟入門！完全ガイド</a>
- <a href="./cdk-overview/index.html#0" target="_blank">【初心者向け】AWS CDK 入門！完全ガイド</a>
- AWS CLI
- AWS SDK

### 移行とデータ転送

- AWS Application Discovery Service
- <a href="./dms-overview/index.html#0" target="_blank">【初心者向け】AWS Database Migration Service(DMS) 入門！完全ガイド</a>
- AWS Migration Hub
- AWS Application Migration Service

### 分析

- <a href="./glue-overview/index.html#0" target="_blank">【初心者向け】AWS Glue入門！完全ガイド</a>
- <a href="./athena-overview/index.html#0" target="_blank">【初心者向け】Amazon Athena入門！完全ガイド</a>
- <a href="./kinesisdatastreams-overview/index.html#0" target="_blank">【初心者向け】Amazon Kinesis Data Streams入門！完全ガイド</a>
- Amazon Data Firehose
- Amazon QuickSight

### その他

- <a href="./q-overview/index.html#0" target="_blank">【初心者向け】Amazon Q Developer入門！完全ガイド</a>
- <a href="./aws-buildercards/index.html#0" target="_blank">【AWS学習】AWS BuilderCards 2nd Edition 完全ガイド</a>
- <a href="./sagemaker-overview/index.html#0" target="_blank">【初心者向け】Amazon SageMaker 入門！完全ガイド</a>

## AWS 認定資格勉強資料

- <a href="./aws-certified/index.html#0" target="_blank">【初心者向け】AWS 認定 完全ガイド</a>
- <a href="./aws-certified-dva-keyword/index.html#0" target="_blank">AWS Certified Developer - Associate 認定</a>
