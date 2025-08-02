resource "aws_api_gateway_rest_api" "banking_api" {
  name        = "BankingServiceAPI"
  description = "API for Banking Service"
}

resource "aws_api_gateway_resource" "account" {
  rest_api_id = aws_api_gateway_rest_api.banking_api.id
  parent_id   = aws_api_gateway_rest_api.banking_api.root_resource_id
  path_part   = "account"
}

resource "aws_api_gateway_method" "post_account" {
  rest_api_id   = aws_api_gateway_rest_api.banking_api.id
  resource_id   = aws_api_gateway_resource.account.id
  http_method   = "POST"
  authorization = "NONE"
}

resource "aws_api_gateway_integration" "lambda_account" {
  rest_api_id = aws_api_gateway_rest_api.banking_api.id
  resource_id = aws_api_gateway_resource.account.id
  http_method = aws_api_gateway_method.post_account.http_method
  integration_http_method = "POST"
  type                    = "AWS_PROXY"
  uri                     = aws_lambda_function.account_lambda.invoke_arn
}

# Outputs for integration URI in variables
