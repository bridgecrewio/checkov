# pass

resource "aws_redshift_cluster" "logging_block" {
  cluster_identifier = "logging-block"
  node_type          = "ra3.large"
  cluster_type       = "single-node"

  logging {
    enable        = true
    bucket_name   = "redshift-audit-logs"
    s3_key_prefix = "logging-block/"
  }
}

resource "aws_redshift_cluster" "logging_resource_s3" {
  cluster_identifier = "logging-resource-s3"
  node_type          = "ra3.large"
  cluster_type       = "single-node"
}

resource "aws_redshift_logging" "s3" {
  cluster_identifier   = aws_redshift_cluster.logging_resource_s3.id
  log_destination_type = "s3"
  bucket_name          = "redshift-audit-logs"
  s3_key_prefix        = "logging-resource-s3/"
}

resource "aws_redshift_cluster" "logging_resource_cloudwatch" {
  cluster_identifier = "logging-resource-cloudwatch"
  node_type          = "ra3.large"
  cluster_type       = "single-node"
}

resource "aws_redshift_logging" "cloudwatch" {
  cluster_identifier   = aws_redshift_cluster.logging_resource_cloudwatch.cluster_identifier
  log_destination_type = "cloudwatch"
  log_exports          = ["connectionlog", "userlog", "useractivitylog"]
}

# fail

resource "aws_redshift_cluster" "no_logging" {
  cluster_identifier = "no-logging"
  node_type          = "ra3.large"
  cluster_type       = "single-node"
}

resource "aws_redshift_cluster" "logging_disabled" {
  cluster_identifier = "logging-disabled"
  node_type          = "ra3.large"
  cluster_type       = "single-node"

  logging {
    enable = false
  }
}

resource "aws_redshift_cluster" "logging_without_enable" {
  cluster_identifier = "logging-without-enable"
  node_type          = "ra3.large"
  cluster_type       = "single-node"

  logging {
    bucket_name = "redshift-audit-logs"
  }
}
