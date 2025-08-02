# S3 Bucket for KYC document uploads
resource "aws_s3_bucket" "kyc_docs" {
  bucket = "kyc-documents-${var.environment}-${random_id.rand.hex}"
  force_destroy = true

  tags = {
    Environment = var.environment
  }
}

resource "random_id" "rand" {
  byte_length = 4
}

# SQS for asynchronous event-driven processing
resource "aws_sqs_queue" "kyc_events" {
  name = "kyc-events-${var.environment}"
}

# Secrets Manager for KYC API keys/secrets
resource "aws_secretsmanager_secret" "kyc_api" {
  name = "kyc-api-key"
}

resource "aws_secretsmanager_secret_version" "kyc_api_ver" {
  secret_id     = aws_secretsmanager_secret.kyc_api.id
  secret_string = jsonencode({ "api_key" = "dummy-for-local" })
}
