variable "acl" {
  default = "public-read"
}

resource "aws_s3_bucket" "bucket" {
  bucket = "bucket"
  acl    = var.acl
}
