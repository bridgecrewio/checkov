#pass
resource "aws_route53_zone" "pass" {
  name = "pass"
}
resource "aws_route53_key_signing_key" "pass" {
  hosted_zone_id             = aws_route53_zone.pass.id
  key_management_service_arn = aws_kms_key.pass.arn
  name                       = "pass"
}

resource "aws_route53_hosted_zone_dnssec" "pass" {
  depends_on = [
    aws_route53_key_signing_key.pass
  ]
  hosted_zone_id = aws_route53_key_signing_key.pass.hosted_zone_id
}

# private hosted zone with inline VPC configuration block
resource "aws_route53_zone" "private_with_inline_vpc" {
  name = "private"

  vpc {
    vpc_id = "vpc-1a2b3c4d"
  }
}

# private hosted zone with connected aws_route53_zone_association
resource "aws_route53_zone" "private_with_zone_association" {
  name = "private"
}

resource "aws_route53_zone_association" "private" {
  zone_id = aws_route53_zone.private_with_zone_association.zone_id
  vpc_id  = "vpc-1a2b3c4d"
}

#fail with signing key only, signing is not enabled without aws_route53_hosted_zone_dnssec
resource "aws_route53_zone" "pass_signing_key" {
  name = "pass"
}

resource "aws_route53_key_signing_key" "fail" {
  hosted_zone_id             = aws_route53_zone.pass_signing_key.id
  key_management_service_arn = aws_kms_key.pass_signing_key.arn
  name                       = "pass"
}

#fail2
resource "aws_route53_zone" "fail2" {
  name = "fail2"
}
#pass with explicit SIGNING status
resource "aws_route53_zone" "pass_signing" {
  name = "pass"
}

resource "aws_route53_hosted_zone_dnssec" "pass_signing" {
  hosted_zone_id = aws_route53_zone.pass_signing.id
  signing_status = "SIGNING"
}

#fail with signing explicitly disabled
resource "aws_route53_zone" "fail_not_signing" {
  name = "fail"
}

resource "aws_route53_hosted_zone_dnssec" "fail_not_signing" {
  hosted_zone_id = aws_route53_zone.fail_not_signing.id
  signing_status = "NOT_SIGNING"
}

#fail with signing explicitly disabled, dnssec wired through the signing key
resource "aws_route53_zone" "fail_not_signing_via_ksk" {
  name = "fail"
}

resource "aws_route53_key_signing_key" "fail_not_signing_via_ksk" {
  hosted_zone_id             = aws_route53_zone.fail_not_signing_via_ksk.id
  key_management_service_arn = aws_kms_key.fail_not_signing_via_ksk.arn
  name                       = "fail"
}

resource "aws_route53_hosted_zone_dnssec" "fail_not_signing_via_ksk" {
  hosted_zone_id = aws_route53_key_signing_key.fail_not_signing_via_ksk.hosted_zone_id
  signing_status = "NOT_SIGNING"
}
