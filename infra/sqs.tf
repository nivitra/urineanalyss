resource "aws_sqs_queue" "celery_broker" {
  name                      = "celery-broker-queue"
  delay_seconds             = 0
  max_message_size          = 262144
  message_retention_seconds = 86400
  receive_wait_time_seconds = 10
  visibility_timeout_seconds = 60
}

resource "aws_sqs_queue" "celery_broker_dlq" {
  name = "celery-broker-dlq"
}
