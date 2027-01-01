resource "aws_dms_endpoint" "pass_source_1" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "source"
  engine_name                 = "aurora"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "test"
  ssl_mode                    = "require"
  username = "test"
}

resource "aws_dms_endpoint" "pass_source_2" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "source"
  engine_name                 = "s3"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "none"
  ssl_mode                    = "none"
  username = "test"
}

resource "aws_dms_endpoint" "pass_target_1" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "target"
  engine_name                 = "aurora"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "none"
  ssl_mode                    = "require"
  username = "test"
}

resource "aws_dms_endpoint" "pass_target_2" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "target"
  engine_name                 = "s3"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "none"
  ssl_mode                    = "none"
  username = "test"
}

resource "aws_dms_endpoint" "fail_source" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "source"
  engine_name                 = "aurora"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "test"
  ssl_mode                    = "none"
  username = "test"
}

resource "aws_dms_endpoint" "fail_target" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "target"
  engine_name                 = "aurora"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "none"
  ssl_mode                    = "none"
  username = "test"
}

resource "aws_dms_endpoint" "pass_unknown_endpoint_type" {
  certificate_arn             = "arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012"
  database_name               = "test"
  endpoint_id                 = "test-dms-endpoint-tf"
  endpoint_type               = "foo"
  engine_name                 = "aurora"
  extra_connection_attributes = ""
  kms_key_arn                 = "arn:aws:kms:us-east-1:123456789012:key/12345678-1234-1234-1234-123456789012"
  password                    = "test"
  port                        = 3306
  server_name                 = "test"
  ssl_mode                    = "none"
  username = "test"
}

resource "aws_dms_endpoint" "fail_source_no_ssl_mode" {
  endpoint_id   = "test-dms-endpoint-tf"
  endpoint_type = "source"
  engine_name   = "aurora"
  password      = "test"
  port          = 3306
  server_name   = "test"
  username      = "test"
}

resource "aws_dms_endpoint" "fail_target_no_ssl_mode" {
  endpoint_id   = "test-dms-endpoint-tf"
  endpoint_type = "target"
  engine_name   = "aurora"
  password      = "test"
  port          = 3306
  server_name   = "test"
  username      = "test"
}

resource "aws_dms_endpoint" "pass_source_exempt_no_ssl_mode" {
  endpoint_id   = "test-dms-endpoint-tf"
  endpoint_type = "source"
  engine_name   = "s3"
  password      = "test"
  port          = 3306
  server_name   = "test"
  username      = "test"
}

variable "ssl_mode" {}

resource "aws_dms_endpoint" "unknown_source_var_ssl_mode" {
  endpoint_id   = "test-dms-endpoint-tf"
  endpoint_type = "source"
  engine_name   = "aurora"
  password      = "test"
  port          = 3306
  server_name   = "test"
  ssl_mode      = var.ssl_mode
  username      = "test"
}

resource "aws_dms_endpoint" "pass_target_verify_full" {
  endpoint_id   = "test-dms-endpoint-tf"
  endpoint_type = "target"
  engine_name   = "aurora"
  password      = "test"
  port          = 3306
  server_name   = "test"
  ssl_mode      = "verify-full"
  username      = "test"
}
