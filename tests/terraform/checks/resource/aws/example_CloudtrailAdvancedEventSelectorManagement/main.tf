resource "aws_cloudtrail" "pass_management_and_data" {
  name           = "pass-management-and-data"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Log all management events"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
  }

  advanced_event_selector {
    name = "Log S3 object-level data events"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
    field_selector {
      field  = "resources.type"
      equals = ["AWS::S3::Object"]
    }
  }
}

resource "aws_cloudtrail" "pass_split_read_write_management" {
  name           = "pass-split-read-write-management"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Read-only management events"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field  = "readOnly"
      equals = ["true"]
    }
  }

  advanced_event_selector {
    name = "Write-only management events"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field  = "readOnly"
      equals = ["false"]
    }
  }
}

resource "aws_cloudtrail" "pass_management_excluding_kms" {
  name           = "pass-management-excluding-kms"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Log management events excluding KMS and RDS Data API"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field      = "eventSource"
      not_equals = ["kms.amazonaws.com", "rdsdata.amazonaws.com"]
    }
  }
}

resource "aws_cloudtrail" "fail_data_only" {
  name           = "fail-data-only"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Log S3 data events only"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
    field_selector {
      field  = "resources.type"
      equals = ["AWS::S3::Object"]
    }
  }
}

resource "aws_cloudtrail" "fail_readonly_management_only" {
  name           = "fail-readonly-management-only"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Read-only management events only"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field  = "readOnly"
      equals = ["true"]
    }
  }
}

resource "aws_cloudtrail" "fail_writeonly_management_only" {
  name           = "fail-writeonly-management-only"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Write-only management events only"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field  = "readOnly"
      equals = ["false"]
    }
  }
}

resource "aws_cloudtrail" "fail_management_narrowed_by_event_source" {
  name           = "fail-management-narrowed-by-event-source"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Management events narrowed to S3"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field  = "eventSource"
      equals = ["s3.amazonaws.com"]
    }
  }
}

resource "aws_cloudtrail" "unknown_no_advanced_selector" {
  name           = "unknown-no-advanced-selector"
  s3_bucket_name = "example-cloudtrail-bucket"
}

resource "aws_cloudtrail" "unknown_legacy_event_selector" {
  name           = "unknown-legacy-event-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  event_selector {
    read_write_type           = "All"
    include_management_events = true
  }
}

variable "dynamic_selectors" {
  type = list(object({
    name = string
  }))
  default = []
}

resource "aws_cloudtrail" "unknown_dynamic_advanced_selector" {
  name           = "unknown-dynamic-advanced-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  dynamic "advanced_event_selector" {
    for_each = var.dynamic_selectors
    content {
      name = advanced_event_selector.value.name
      field_selector {
        field  = "eventCategory"
        equals = ["Management"]
      }
    }
  }
}
