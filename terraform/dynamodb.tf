resource "aws_dynamodb_table" "accounts" {
  name           = "Accounts"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "AccountId"
  attribute {
    name = "AccountId"
    type = "S"
  }
  tags = {
    Environment = var.environment
  }
}

resource "aws_dynamodb_table" "kyc" {
  name           = "KYCRecords"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "CustomerId"
  attribute {
    name = "CustomerId"
    type = "S"
  }
  tags = {
    Environment = var.environment
  }
}

resource "aws_dynamodb_table" "transactions" {
  name           = "Transactions"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "TransactionId"
  attribute {
    name = "TransactionId"
    type = "S"
  }
  tags = {
    Environment = var.environment
  }
}
