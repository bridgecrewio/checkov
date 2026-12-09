resource "aws_ecr_registry_scanning_configuration" "basic" {
  scan_type = "BASIC"

  rule {
    scan_frequency = "SCAN_ON_PUSH"
    repository_filter {
      filter      = "prod*"
      filter_type = "WILDCARD"
    }
    repository_filter {
      filter      = "*-scan"
      filter_type = "WILDCARD"
    }
    repository_filter {
      filter      = "app"
      filter_type = "WILDCARD"
    }
  }

  rule {
    scan_frequency = "MANUAL"
    repository_filter {
      filter      = "manual"
      filter_type = "WILDCARD"
    }
  }
}

# pass

resource "aws_ecr_repository" "prefix" {
  name = "prod-api"
}

resource "aws_ecr_repository" "suffix" {
  name = "web-scan"
}

resource "aws_ecr_repository" "substring" {
  name = "my-app-repo"
}

resource "aws_ecr_repository" "repository_level" {
  name = "stg"

  image_scanning_configuration {
    scan_on_push = true
  }
}

# fail

resource "aws_ecr_repository" "no_match" {
  name = "staging"
}

resource "aws_ecr_repository" "prefix_not_anchored" {
  name = "my-prod"
}

resource "aws_ecr_repository" "manual" {
  name = "manual-repo"
}
