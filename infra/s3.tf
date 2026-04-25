resource "aws_s3_bucket" "medical_records" {
  bucket = "urine-strip-medical-records-7years"
  object_lock_enabled = true
}

resource "aws_s3_bucket_object_lock_configuration" "worm" {
  bucket = aws_s3_bucket.medical_records.id

  rule {
    default_retention {
      mode = "COMPLIANCE"
      days = 2555 # 7 years
    }
  }
}
