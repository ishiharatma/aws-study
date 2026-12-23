"""学習ロードマップ(docs/roadmap/index.html)を生成する。

使い方: python3 tools/gen_roadmap.py [出力先]
分野・項目を変えるときは、下の station() の行を編集して再実行する。
行の書式: 項目名 | アイコン(*は略称) | 記事ID(=表示名) | 注記 | キー | 公式URL
注記の先頭が ! の項目は、学習済みの集計に含めない。
キーは学習記録の保存に使うため、公開後は変えない。
"""
import base64
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ICONS = os.path.join(ROOT, "images/icons/64")
A = "https://aws.amazon.com/jp/"
D = "https://docs.aws.amazon.com/ja_jp/"
W = D + "whitepapers/latest/"

icons = {}
stations = []


def article(ref):
    id_, _, text = ref.partition("=")
    if not os.path.exists(f"{ROOT}/docs/{id_}/index.html"):
        raise SystemExit(f"記事が見つかりません: {id_}")
    return {"id": id_, "t": text or "解説記事"}


def icon(name):
    for prefix in ("Amazon-", "AWS-", ""):
        path = f"{ICONS}/Arch_{prefix}{name}_64.png"
        if os.path.exists(path):
            with open(path, "rb") as f:
                icons[name] = "data:image/png;base64," + base64.b64encode(f.read()).decode()
            return name
    raise SystemExit(f"アイコンが見つかりません: {name}")


def station(phase, id_, name, short, color, domain, rows, rel=()):
    items = []
    for row in rows.strip().split("\n"):
        p = [x.strip() for x in row.split("|")] + [""] * 6
        slug = re.sub(r"[^a-z0-9]+", "-", (p[4] or p[0]).lower()).strip("-")
        it = {"n": p[0], "k": f"{id_}-{slug}"}
        if p[1].startswith("*"):
            it["ab"] = p[1][1:]
        elif p[1]:
            it["icon"] = icon(p[1])
        if p[2]:
            it["a"] = [article(x) for x in p[2].split(",")]
        if p[3]:
            if p[3][0] == "!":
                it["old"] = 1
            it["note"] = p[3].lstrip("!")
        if p[5]:
            it["u"] = p[5].replace("A:", A, 1).replace("D:", D, 1).replace("W:", W, 1)
        items.append(it)
    stations.append(dict(ph=phase, id=id_, name=name, short=short, c=color, dom=domain,
                         items=items, rel=[article(r) for r in rel]))


INK, RED, ORANGE, GREEN = "var(--basic)", "#dd344c", "#ed7100", "#7aa116"
PURPLE, MAGENTA, PINK, TEAL = "#8c4fff", "#c925d1", "#e7157b", "#01a88d"
D1, D2, D3, D4, D5 = "分野1 設計と実装", "分野2 セキュリティと統制", "分野3 コスト", "分野4 移行と事業継続", "分野5 運用と自動化"

# ---------- 第1段階: 基礎 ----------
station(0, "basic", "クラウドとAWSの基礎", "基礎知識", INK, "", """
クラウド（クラウドサービス）とは？||||cloud|A:what-is-cloud-computing/
AWSとは||||aws|A:what-is-aws/
クラウドコンピューティングの6つの長所||||six|W:aws-overview/six-advantages-of-cloud-computing.html
AWSのクラウドが選ばれる10の理由||||ten|A:aws-ten-reasons/
グローバルインフラストラクチャ||||infra|A:about-aws/global-infrastructure/
責任共有モデル||||shared|A:compliance/shared-responsibility-model/
Well-Architected Framework||||wa|A:architecture/well-architected/
AWSクラウド導入フレームワーク（CAF）||||caf|A:cloud-adoption-framework/
3層アーキテクチャとは||||tier
タグ戦略||||tag|W:tagging-best-practices/tagging-best-practices.html
コスト最適化の考え方||||cost|A:aws-cost-management/cost-optimization/
用語集||||glossary|D:glossary/latest/reference/glos-chap.html
AWSマンガ||||manga|A:campaigns/manga/series/
""", ["aws-study-guide-2027=AWS勉強完全ガイド 2027", "aws-certified=AWS認定ガイド", "aws-buildercards=BuilderCardsガイド"])
station(0, "account", "アカウントとIAM", "アカウントとIAM", RED, D2, """
アカウント作成後の初期設定||aws-account-Initial-setting||setup
MFA||||mfa|D:IAM/latest/UserGuide/id_credentials_mfa.html
AWS IAM|Identity-and-Access-Management|iam-overview
AWS IAM Identity Center|IAM-Identity-Center|iam-identity-center-overview
AWS CLI|*CLI||||A:cli/
AWS CloudShell|CloudShell||||A:cloudshell/
""")
station(0, "network", "ネットワークとコンテンツ配信", "ネットワーク", PURPLE, D1, """
Amazon VPC|Virtual-Private-Cloud|vpc-overview
Elastic Load Balancing（ELB）|Elastic-Load-Balancing|elb-overview||elb
Amazon Route 53|Route-53|route53-overview
Amazon CloudFront|CloudFront|cloudfront-overview
""")
station(0, "compute", "コンピューティング", "コンピューティング", ORANGE, D1 + "、" + D3, """
Amazon EC2|EC2|ec2-overview||ec2
Amazon EC2 Auto Scaling|EC2-Auto-Scaling||||A:ec2/autoscaling/
Amazon EC2 スポットインスタンス|*Spot|||spot|A:ec2/spot/
Application Auto Scaling|*AAS||||D:autoscaling/application/userguide/what-is-application-auto-scaling.html
AWS Elastic Beanstalk|*EB||||A:elasticbeanstalk/
Amazon Lightsail|Lightsail||!任意。SAP-C03では出題対象外||A:lightsail/
AWS Batch|Batch||!任意。SAP-C03の対象サービス一覧に記載なし||A:batch/
""")
station(0, "storage", "ストレージ", "ストレージ", GREEN, D1 + "、" + D3, """
Amazon S3 / S3 Glacier|Simple-Storage-Service|s3-overview||s3
Amazon EBS|Elastic-Block-Store|ebs-overview
Amazon EFS|EFS|efs-overview
Amazon FSx|FSx|fsx-overview
""")
station(0, "database", "データベース", "データベース", MAGENTA, D1 + "、" + D3, """
Amazon RDS|RDS|rds-overview
Amazon Aurora|Aurora|aurora-overview,rds-aurora-overview=RDSとの違い
Amazon DynamoDB|DynamoDB|dynamodb-overview
Amazon ElastiCache|ElastiCache|elasticache-overview
Amazon MemoryDB|*Mem||||A:memorydb/
Amazon DocumentDB|DocumentDB||||A:documentdb/
Amazon Neptune|*Nep||||A:neptune/
Amazon Keyspaces|*Key||||A:keyspaces/
Amazon Timestream|*TS||||A:timestream/
""")
# ---------- 第2段階: SAA ----------
station(1, "serverless", "サーバーレスとアプリケーション統合", "サーバーレスと連携", PINK, D1, """
AWS Lambda|Lambda|lambda-overview,lambda-event-vs-web-vs-microvms=実行形態の比較,lambda-durable-functions-overview=durable functions
Amazon API Gateway|API-Gateway|apigw-overview
Amazon SQS|Simple-Queue-Service|sqs-overview
Amazon SNS|Simple-Notification-Service|sns-overview
Amazon EventBridge|EventBridge|eventbridge-overview
AWS Step Functions|Step-Functions|stepfunctions-overview
Amazon MQ|MQ||||A:amazon-mq/
""", ["lambda-web-adapter-overview=Lambda Web Adapter", "lambda-microvms-overview=Lambda MicroVMs"])
station(1, "containers", "コンテナ", "コンテナ", ORANGE, D1, """
コンテナの基礎||container-overview||basics
Amazon ECR|*ECR||||A:ecr/
Amazon ECS|Elastic-Container-Service|ecs-overview
AWS Fargate|Fargate||||A:fargate/
Amazon EKS|Elastic-Kubernetes-Service|ecs-vs-eks=ECSとの比較
""")
station(1, "operations", "監視と運用", "監視と運用", PINK, D5, """
Amazon CloudWatch|CloudWatch|cloudwatch-overview,log-retention-design=ログ保持設計
AWS CloudTrail|CloudTrail|cloudtrail-overview
AWS Config|Config||||A:config/
AWS Systems Manager|Systems-Manager|ssm-overview=概要,ssm-nodes-overview=ノード,ssm-apps-overview=アプリ,ssm-ops-overview=運用,ssm-changes-overview=変更
AWS X-Ray|X-Ray||||https://aws.amazon.com/cloudwatch/features/application-observability-apm/
AWS Distro for OpenTelemetry|*OTel||||A:otel/
AWS Trusted Advisor|Trusted-Advisor||||A:premiumsupport/technology/trusted-advisor/
Service Quotas|*SQ||||D:servicequotas/latest/userguide/intro.html
""")
station(1, "security", "セキュリティ", "セキュリティ", RED, D2, """
AWS KMS|Key-Management-Service|kms-overview
AWS Secrets Manager|Secrets-Manager|secretsmanager-overview
AWS Certificate Manager（ACM）|Certificate-Manager|acm-overview||acm
Amazon Cognito|Cognito|cognito-overview
AWS WAF|WAF|waf-and-shield-overview
AWS Shield|Shield|waf-and-shield-overview
Amazon GuardDuty|GuardDuty|guardduty-overview,guardduty-s3-malware-protection-overview=S3マルウェア対策
AWS Security Hub|Security-Hub|securityhub-overview
Amazon Inspector|Inspector||||A:inspector/
AWS CloudHSM|*HSM||||A:cloudhsm/
AWS Artifact|*Art||||A:artifact/
""")
C = "codexx-overview=Code兄弟の解説記事"
station(1, "iac", "IaCとCI/CD", "IaCとCI/CD", MAGENTA, D5, f"""
AWS CloudFormation|CloudFormation|cfn-overview
AWS CDK|Cloud-Development-Kit|cdk-overview
AWS CodeCommit|CodeCommit|{C}
AWS CodeBuild|CodeBuild|{C}
AWS CodeDeploy|CodeDeploy|{C}
AWS CodePipeline|CodePipeline|{C}
AWS SDK|*SDK||||https://builder.aws.com/build/tools
AWS Cloud9|*C9||!新規受付を停止（2024年7月発表）
AWS CodeStar|*CS||!提供終了（2024年7月）
""")
station(1, "analytics", "分析", "分析", PURPLE, D1, """
Amazon Athena|Athena|athena-overview
AWS Glue|Glue|glue-overview
Amazon Kinesis Data Streams|Kinesis|kinesisdatastreams-overview||kinesis
Amazon Data Firehose|Data-Firehose||||A:firehose/
Amazon Redshift|Redshift|redshift-overview
AWS Lake Formation|Lake-Formation||||A:lake-formation/
Amazon EMR|EMR||||A:emr/
Amazon MSK|*MSK||||A:msk/
Amazon OpenSearch Service|*OS||||A:opensearch-service/
AWS Clean Rooms|*CR||||A:clean-rooms/
Amazon QuickSight|QuickSight||2025年10月にAmazon Quick Suiteへ統合||https://aws.amazon.com/quick/quicksight/
""")
# ---------- 第3段階: SAP ----------
station(2, "governance", "マルチアカウント統制", "マルチアカウント統制", PINK, D2, """
AWS Organizations|Organizations|organizations-overview
サービスコントロールポリシー（SCP）|*SCP|||scp|D:organizations/latest/userguide/orgs_manage_policies_scps.html
リソースコントロールポリシー（RCP）|*RCP|||rcp|D:organizations/latest/userguide/orgs_manage_policies_rcps.html
クロスアカウントのIAM設計|Identity-and-Access-Management|iam-multi-account||xiam
AWS Control Tower|*CT||||A:controltower/
AWS Resource Access Manager（RAM）|*RAM|||ram|A:ram/
CloudFormation StackSets|CloudFormation||||D:AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html
IAM Access Analyzer|*IAA||||D:IAM/latest/UserGuide/what-is-access-analyzer.html
Amazon Security Lake|Security-Lake||||A:security-lake/
AWS Directory Service|Directory-Service||||A:directoryservice/
AWS Verified Access|Verified-Access||||A:verified-access/
Amazon Verified Permissions|*AVP||||A:verified-permissions/
""", ["team-overview=一時的な権限昇格（TEAM）"])
station(2, "cost", "コスト管理と購入オプション", "コスト管理", GREEN, D3, """
AWS Cost Explorer|*CE|cost-explorer-overview
AWS Budgets|*Bud||||A:aws-cost-management/aws-budgets/
AWS Cost and Usage Report|*CUR||||D:cur/latest/userguide/what-is-cur.html
AWS Cost Categories|*Cat||||A:aws-cost-management/aws-cost-categories/
AWS Cost Anomaly Detection|*CAD||||A:aws-cost-management/aws-cost-anomaly-detection/
Savings Plans|*SP||||A:savingsplans/
リザーブドインスタンス|*RI|||ri|A:ec2/pricing/reserved-instances/
AWS Compute Optimizer|*CO||||A:compute-optimizer/
""", ["aurora-backup-cost=Auroraのバックアップ課金"])
station(2, "hybrid", "大規模・ハイブリッドネットワーク", "ハイブリッド接続", PURPLE, D1, """
AWS Transit Gateway|Transit-Gateway|transitgw-overview
AWS PrivateLink|*PL||||A:privatelink/
AWS VPN|*VPN||||A:vpn/
AWS Direct Connect|Direct-Connect|directconnect-overview
ハイブリッドDNS（Route 53 Resolver）|Route-53|||dns|D:Route53/latest/DeveloperGuide/resolver.html
AWS Network Firewall|*NFW||||A:network-firewall/
AWS Global Accelerator|*GA||||A:global-accelerator/
AWS Cloud WAN|*WAN||||A:cloud-wan/
Amazon VPC Lattice|*Lat|vpc-lattice-overview
VPC IPAM|*IPAM||||D:vpc/latest/ipam/what-it-is-ipam.html
IPv6 / デュアルスタック移行|*IPv6|||ipv6|D:vpc/latest/userguide/vpc-migrate-ipv6.html
AWS Outposts / Local Zones|*Edge|||outposts|A:outposts/
""")
station(2, "migration", "移行とモダナイゼーション", "移行", TEAL, D4, """
移行戦略（7R）|*7R|||7r|D:prescriptive-guidance/latest/large-migration-guide/migration-strategies.html
AWS Transform|*Tfm||||A:transform/
AWS Transform MGN|*MGN||旧 AWS Application Migration Service|mgn|A:application-migration-service/
AWS Database Migration Service（DMS）|Database-Migration-Service|dms-overview||dms
AWS Schema Conversion Tool（SCT）|*SCT|||sct|A:dms/features/
AWS DataSync|*Sync||||A:datasync/
AWS Storage Gateway|*SGW||||A:storagegateway/
AWS Transfer Family|*TF||||A:aws-transfer-family/
AWS Data Transfer Terminal|*DTT||||D:datatransferterminal/latest/userguide/what-is-dtt.html
Amazon AppFlow|*Flow||||A:appflow/
AWS Application Discovery Service|*ADS||!新規受付を停止（2025年11月）。後継はAWS Transform
AWS Migration Hub|*Hub||!新規受付を停止（2025年11月）。後継はAWS Transform
""")
station(2, "resilience", "事業継続と災害対策", "災害対策", GREEN, D4, """
DR戦略（RTOとRPO）|*DR|||dr|W:disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html
AWS Backup|Backup|backup-overview=概要,backup-advanced=応用,backup-retention-design=保持期間設計
AWS Elastic Disaster Recovery|*DRS||||A:disaster-recovery/
Amazon Data Lifecycle Manager|*DLM||||D:ebs/latest/userguide/snapshot-lifecycle.html
S3 Object Lock|Simple-Storage-Service||||D:AmazonS3/latest/userguide/object-lock.html
Amazon Application Recovery Controller|*ARC||||A:application-recovery-controller/
AWS Resilience Hub|*RH||||A:resilience-hub/
AWS Fault Injection Service|*FIS||||A:fis/
""")
station(2, "ai", "生成AIと機械学習", "生成AI", TEAL, D1 + "、" + D2, """
Amazon Bedrock|Bedrock|bedrock-apigw-tried-it=画像生成アプリを作る||bedrock|A:bedrock/
Bedrock Knowledge Bases（RAG）|Bedrock|||kb|A:bedrock/knowledge-bases/
Bedrock Guardrails|Bedrock||||A:bedrock/guardrails/
Bedrock AgentCore|Bedrock||||A:bedrock/agentcore/
Amazon SageMaker AI|*SM|sagemaker-overview
""")


def main():
    keys = [i["k"] for s in stations for i in s["items"]]
    if len(keys) != len(set(keys)):
        raise SystemExit("キーが重複しています")
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(ROOT, "tools/roadmap_template.html"), encoding="utf-8") as f:
        html = f.read()
    html = html.replace("/*DATA*/", dump(stations)).replace("/*ICON*/", dump(icons))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "docs/roadmap/index.html")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    n = sum("old" not in i for s in stations for i in s["items"])
    print(f"{len(stations)}分野 / {n}項目(集計対象) / 全{len(keys)}項目 -> {out}")


if __name__ == "__main__":
    main()
