resource "aws_lambda_function" "monitoring_lambda" {
  function_name = "SQSMonitoringConsumer"
  filename      = "lambdas/monitoring/app.zip"
  handler       = "app.lambda_handler"
  runtime       = "python3.10"
  role          = aws_iam_role.lambda_exec_role.arn
  environment {
    variables = {
      # Add as needed
    }
  }
}

resource "aws_lambda_event_source_mapping" "monitoring_from_sqs" {
  event_source_arn = aws_sqs_queue.kyc_events.arn
  function_name    = aws_lambda_function.monitoring_lambda.arn
  batch_size       = 1
  enabled          = true
}
