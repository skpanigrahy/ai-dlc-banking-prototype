variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "environment" {
  type    = string
  default = "dev"
}


// Add KYC_DOCS_BUCKET environment variable in Terraform.
variable "kyc_docs_bucket" {
  type    = string
  default = "kyc-documents-${var.environment}-${random_id.rand.hex}"
}