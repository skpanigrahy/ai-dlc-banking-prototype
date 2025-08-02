# AI-DLC Banking Prototype

This repository demonstrates a practical AI-Driven Development Lifecycle (AI-DLC) prototype for a banking microservice built on AWS.

## Features

- Account creation, KYC workflow, and transaction logging microservices
- Infrastructure as Code using Terraform (API Gateway, Lambda, DynamoDB, S3, SQS)
- AI-assisted coding, testing, and documentation concepts
- Automated testing with pytest
- OpenAPI spec for REST APIs
- Sample AI prompts for Amazon Q Developer / Bedrock
### KYC Documents (S3)
- Upload and retrieve customer KYC docs securely.
- Bucket name output by Terraform.

### Event Processing (SQS)
- Asynchronous actions after KYC or Transactions.
- Lambda can consume from the SQS queue when needed.

### Monitoring
- CloudWatch alarms on Lambda errors; logs retained 14 days.
- Extend with metric filters for suspicious activity.


## Prerequisites

- AWS Account with appropriate IAM permissions
- Terraform CLI installed
- Python 3.10+
- AWS CLI configured with your credentials
- IDE supporting Amazon Q Developer plugin recommended

## Getting Started

1. Clone the repo

git clone https://github.com/skpanigrahy/ai-dlc-banking-prototype.git
cd ai-dlc-banking-prototype


2. Deploy infrastructure

cd terraform
terraform init
terraform apply


3. Install Lambda dependencies (optional local testing)

pip install -r ../lambdas/account/requirements.txt


4. Run tests

pytest ../tests/


5. Invoke APIs via deployed API Gateway endpoint.

## AI Prompt Examples

Please check `AI_PROMPTS.md` for suggested AI agent prompts during SDLC phases.

## License

MIT License
