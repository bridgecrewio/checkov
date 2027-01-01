resource "aws_flow_log" "example" {
  iam_role_arn    = "arn"
  log_destination = "log"
  traffic_type    = "ALL"
  vpc_id          = aws_vpc.ok_vpc.id
}

resource "aws_vpc" "not_ok_vpc" {
  cidr_block = "10.0.0.0/16"
}

resource "aws_vpc" "ok_vpc" {
  cidr_block = "10.0.0.0/16"
}

resource "aws_vpc" "reject_only_vpc" {
  cidr_block = "10.1.0.0/16"
}

resource "aws_flow_log" "reject_only" {
  iam_role_arn    = "arn"
  log_destination = "log"
  traffic_type    = "REJECT"
  vpc_id          = aws_vpc.reject_only_vpc.id
}

resource "aws_vpc" "accept_only_vpc" {
  cidr_block = "10.2.0.0/16"
}

resource "aws_flow_log" "accept_only" {
  iam_role_arn    = "arn"
  log_destination = "log"
  traffic_type    = "ACCEPT"
  vpc_id          = aws_vpc.accept_only_vpc.id
}
