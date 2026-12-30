resource "aws_sqs_queue" "fail" {
  name              = "example-queue"
  kms_master_key_id = "alias/aws/sqs"
}

resource "aws_sqs_queue" "fail_alias_arn" {
  name              = "example-queue"
  kms_master_key_id = "arn:aws:kms:us-east-1:123456789012:alias/aws/sqs"
}

# No kms_master_key_id means SSE-SQS with SQS owned keys, not a customer CMK.
resource "aws_sqs_queue" "fail_no_kms_key" {
  name = "example-queue"
}

resource "aws_sqs_queue" "fail_sqs_managed_sse" {
  name                    = "example-queue"
  sqs_managed_sse_enabled = true
}

resource "aws_sqs_queue" "fail_empty_kms_key" {
  name              = "example-queue"
  kms_master_key_id = ""
}

resource "aws_sqs_queue" "pass_cmk_alias" {
  name              = "example-queue"
  kms_master_key_id = "alias/my-cmk"
}

resource "aws_sqs_queue" "pass_cmk_arn" {
  name              = "example-queue"
  kms_master_key_id = "arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab"
}
