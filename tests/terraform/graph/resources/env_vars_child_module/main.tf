variable "acl" {
  default = "public-read"
}

resource "aws_s3_bucket" "bucket" {
  bucket = "bucket"
  acl    = var.acl
}

module "unset" {
  source = "./unset"
}

module "passed" {
  source = "./passed"
  acl    = var.acl
}

module "nested" {
  source = "./nested"
}
