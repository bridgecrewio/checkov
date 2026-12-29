resource "aws_opensearch_domain" "fail" {
  domain_name    = "example"
  engine_version = "Elasticsearch_7.10"

  cluster_config {
    instance_type = "r4.large.search"
  }

  tags = {
    Domain = "TestDomain"
  }
}

resource "aws_opensearch_domain" "pass" {
  domain_name    = "example"
  engine_version = "Elasticsearch_7.10"

  cluster_config {
    dedicated_master_enabled = true
    dedicated_master_count = 3
    instance_type = "r4.large.search"
    zone_awareness_enabled = true
  }

  log_publishing_options {
    cloudwatch_log_group_arn = aws_cloudwatch_log_group.example.arn
    log_type                 = "INDEX_SLOW_LOGS"
  }

  tags = {
    Domain = "TestDomain"
  }
}

resource "aws_opensearch_domain" "fail2" {
  domain_name    = "example"
  engine_version = "Elasticsearch_7.10"

  log_publishing_options {
    cloudwatch_log_group_arn = aws_cloudwatch_log_group.example.arn
    log_type                 = "INDEX_SLOW_LOGS"
    enabled=false
  }
  cluster_config {
    instance_type = "r4.large.search"
    dedicated_master_count = 3
  }

  tags = {
    Domain = "TestDomain"
  }
}

resource "aws_opensearch_domain" "fail_masters_disabled" {
  domain_name = "example"

  cluster_config {
    instance_type            = "r4.large.search"
    dedicated_master_enabled = false
    dedicated_master_count   = 3
    zone_awareness_enabled   = true
  }
}

resource "aws_opensearch_domain" "fail_masters_flag_omitted" {
  domain_name = "example"

  cluster_config {
    instance_type          = "r4.large.search"
    dedicated_master_count = 3
    zone_awareness_enabled = true
  }
}
