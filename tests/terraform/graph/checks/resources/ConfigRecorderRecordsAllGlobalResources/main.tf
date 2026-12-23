resource "aws_config_configuration_recorder" "pass_recorder" {
  name     = "example"
  role_arn = aws_iam_role.r.arn

  recording_group {
    include_global_resource_types = true
  }
  
}

resource "aws_config_configuration_recorder_status" "pass" {
  name       = aws_config_configuration_recorder.pass_recorder.name
  is_enabled = true
}

resource "aws_config_configuration_recorder" "fail_recorder_1" {
  name     = "example"
  role_arn = aws_iam_role.r.arn
  
}

resource "aws_config_configuration_recorder_status" "fail_1" {
  name       = aws_config_configuration_recorder.fail_recorder_1.name
  is_enabled = false
}

resource "aws_config_configuration_recorder" "fail_recorder_2" {
  name     = "example"
  role_arn = aws_iam_role.r.arn
  recording_group {
    include_global_resource_types = false
  }
}

resource "aws_config_configuration_recorder_status" "fail_2" {
  name       = aws_config_configuration_recorder.fail_recorder_2.name
  is_enabled = true
}

# Global types included, but only one resource type is recorded.
resource "aws_config_configuration_recorder" "fail_recorder_narrow" {
  name     = "example"
  role_arn = aws_iam_role.r.arn
  recording_group {
    all_supported                 = false
    include_global_resource_types = true
    resource_types                = ["AWS::S3::Bucket"]
  }
}

# An explicit resource_types list is a narrow recording group even when
# all_supported is left to its default.
resource "aws_config_configuration_recorder" "fail_recorder_resource_types" {
  name     = "example"
  role_arn = aws_iam_role.r.arn
  recording_group {
    include_global_resource_types = true
    resource_types                = ["AWS::S3::Bucket", "AWS::EC2::Instance"]
  }
}

resource "aws_config_configuration_recorder" "pass_recorder_all_supported" {
  name     = "example"
  role_arn = aws_iam_role.r.arn
  recording_group {
    all_supported                 = true
    include_global_resource_types = true
  }
}