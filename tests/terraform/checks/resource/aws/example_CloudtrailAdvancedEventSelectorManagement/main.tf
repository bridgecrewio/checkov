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

resource "aws_cloudtrail" "pass_static_management_plus_dynamic" {
  name           = "pass-static-management-plus-dynamic"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Static management events"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
  }

  dynamic "advanced_event_selector" {
    for_each = var.dynamic_selectors
    content {
      name = advanced_event_selector.value.name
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

  # Defensive case: AWS rejects eventSource equals on Management selectors
  # for trails, so this ensures non-not_equals operators never falsely pass.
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

resource "aws_cloudtrail" "fail_management_disallowed_event_source_exclusion" {
  name           = "fail-management-disallowed-event-source-exclusion"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Management events excluding IAM"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field      = "eventSource"
      not_equals = ["iam.amazonaws.com"]
    }
  }
}

resource "aws_cloudtrail" "fail_multiple_event_categories" {
  name           = "fail-multiple-event-categories"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Invalid multi-category selector"
    field_selector {
      field  = "eventCategory"
      equals = ["Management", "Data"]
    }
  }
}

resource "aws_cloudtrail" "fail_data_with_dynamic_field_selector" {
  name           = "fail-data-with-dynamic-field-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Data events with dynamic resource type filter"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
    dynamic "field_selector" {
      for_each = var.read_only_filters
      content {
        field  = "resources.type"
        equals = [field_selector.value]
      }
    }
  }
}

resource "aws_cloudtrail" "unknown_data_plus_dynamic_management_selector" {
  name           = "unknown-data-plus-dynamic-management-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Static data events only"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
    field_selector {
      field  = "resources.type"
      equals = ["AWS::S3::Object"]
    }
  }

  dynamic "advanced_event_selector" {
    for_each = var.unresolved_dynamic_selectors
    content {
      name = advanced_event_selector.value.name
      field_selector {
        field  = "eventCategory"
        equals = ["Management"]
      }
    }
  }
}

# Checkov's HCL2 parser collapses both `default = []` and unresolved `for_each = var.*`
# to `for_each: []`, so a dynamic Management selector paired with a static Data selector
# stays UNKNOWN rather than falsely failing parameterized modules.
resource "aws_cloudtrail" "unknown_data_plus_empty_dynamic_management_selector" {
  name           = "fail-data-plus-empty-dynamic-management-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Static data events only"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
    field_selector {
      field  = "resources.type"
      equals = ["AWS::S3::Object"]
    }
  }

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

resource "aws_cloudtrail" "unknown_empty_dynamic_data_selector" {
  name           = "unknown-empty-dynamic-data-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  dynamic "advanced_event_selector" {
    for_each = var.dynamic_selectors
    content {
      name = advanced_event_selector.value.name
      field_selector {
        field  = "eventCategory"
        equals = ["Data"]
      }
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

variable "event_category" {
  type = string
}

variable "read_only_filters" {
  type = list(string)
}

variable "event_source" {
  type = string
}

variable "unresolved_dynamic_selectors" {
  type = list(object({
    name = string
  }))
}

resource "aws_cloudtrail" "fail_data_plus_dynamic_data_selector" {
  name           = "fail-data-plus-dynamic-data-selector"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Static data events"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
  }

  dynamic "advanced_event_selector" {
    for_each = var.dynamic_selectors
    content {
      name = advanced_event_selector.value.name
      field_selector {
        field  = "eventCategory"
        equals = ["Data"]
      }
    }
  }
}

resource "aws_cloudtrail" "fail_readonly_management_with_var_event_source" {
  name           = "fail-readonly-management-with-var-event-source"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Read-only management with variable eventSource exclusion"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    field_selector {
      field  = "readOnly"
      equals = ["true"]
    }
    field_selector {
      field      = "eventSource"
      not_equals = [var.event_source]
    }
  }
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

resource "aws_cloudtrail" "unknown_dynamic_field_selector_first" {
  name           = "unknown-dynamic-field-selector-first"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Management with conditional readOnly filter"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    dynamic "field_selector" {
      for_each = var.read_only_filters
      content {
        field  = "readOnly"
        equals = [field_selector.value]
      }
    }
  }
}

resource "aws_cloudtrail" "unknown_dynamic_field_selector_second" {
  name           = "unknown-dynamic-field-selector-second"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Data events only"
    field_selector {
      field  = "eventCategory"
      equals = ["Data"]
    }
  }

  advanced_event_selector {
    name = "Management with conditional readOnly filter in second selector"
    field_selector {
      field  = "eventCategory"
      equals = ["Management"]
    }
    dynamic "field_selector" {
      for_each = var.read_only_filters
      content {
        field  = "readOnly"
        equals = [field_selector.value]
      }
    }
  }
}

resource "aws_cloudtrail" "unknown_variable_event_category" {
  name           = "unknown-variable-event-category"
  s3_bucket_name = "example-cloudtrail-bucket"

  advanced_event_selector {
    name = "Variable event category"
    field_selector {
      field  = "eventCategory"
      equals = [var.event_category]
    }
  }
}
