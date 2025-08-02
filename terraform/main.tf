provider "aws" {
  region = "ap-south-1"
}

resource "aws_dynamodb_table" "accounts" {
  name           = "Accounts"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "AccountId"
  attribute {
    name = "AccountId"
    type = "S"
  }
  tags = {
    Environment = "dev"
  }
}

module "lambda_account" {
  source = "./lambda_iam"
}

# Add additional DynamoDB tables, S3 buckets, API Gateway, etc., in separate files
