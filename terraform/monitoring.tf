# CloudWatch Log Group for all Lambda logs
resource "aws_cloudwatch_log_group" "lambda_logs" {
  name = "/aws/lambda/banking-service"
  retention_in_days = 14
}

# Alarm if Lambda errors > 0 over any 5-minute window
resource "aws_cloudwatch_metric_alarm" "lambda_errors" {
  alarm_name          = "BankingLambdaErrors"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = "1"
  metric_name         = "Errors"
  namespace           = "AWS/Lambda"
  period              = "300"
  statistic           = "Sum"
  threshold           = "0"
  alarm_description   = "Alarm if any Lambda function has errors"
  actions_enabled     = false
}
