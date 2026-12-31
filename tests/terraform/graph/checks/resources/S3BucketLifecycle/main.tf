resource "aws_s3_bucket" "pass" {
  bucket = "bucket_good"
}


resource "aws_s3_bucket_lifecycle_configuration" "pass" {
  bucket = aws_s3_bucket.pass.id
  rule {
    id     = ""
    status = "Enabled"
  }
}

resource "aws_s3_bucket" "fail" {
  bucket = "bucket_bad_1"
}

# provider v3

resource "aws_s3_bucket" "pass_v3" {
  bucket = "bucket_good"

  lifecycle_rule {
    id                                     = "Delete old incomplete multi-part uploads"
    enabled                                = true
    abort_incomplete_multipart_upload_days = 7
  }
}

# count-based resources

variable "create_bucket" {
  default = true
}

resource "aws_s3_bucket" "pass_count" {
  count  = var.create_bucket ? 1 : 0
  bucket = "bucket_with_count"
}

resource "aws_s3_bucket_lifecycle_configuration" "pass_count" {
  count  = var.create_bucket ? 1 : 0
  bucket = aws_s3_bucket.pass_count[0].id

  rule {
    id     = "expire-old-objects"
    status = "Enabled"

    expiration {
      days = 90
    }
  }
}

resource "aws_s3_bucket" "pass_mixed" {
  bucket = "bucket_mixed"
}

resource "aws_s3_bucket_lifecycle_configuration" "pass_mixed" {
  bucket = aws_s3_bucket.pass_mixed.id

  rule {
    id     = "disabled-rule"
    status = "Disabled"
  }

  rule {
    id     = "enabled-rule"
    status = "Enabled"
  }
}

resource "aws_s3_bucket" "fail_disabled" {
  bucket = "bucket_disabled"
}

resource "aws_s3_bucket_lifecycle_configuration" "fail_disabled" {
  bucket = aws_s3_bucket.fail_disabled.id

  rule {
    id     = "disabled-rule"
    status = "Disabled"
  }
}

resource "aws_s3_bucket" "fail_v3_disabled" {
  bucket = "bucket_v3_disabled"

  lifecycle_rule {
    id      = "disabled-rule"
    enabled = false
  }
}
