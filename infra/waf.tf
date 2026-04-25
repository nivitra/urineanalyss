resource "aws_wafv2_web_acl" "api_protection" {
  name        = "api-protection-acl"
  scope       = "REGIONAL"
  description = "WAF for API Gateway/ALB"

  default_action {
    allow {}
  }

  visibility_config {
    cloudwatch_metrics_enabled = true
    metric_name                = "apiProtectionWaf"
    sampled_requests_enabled   = true
  }
}
