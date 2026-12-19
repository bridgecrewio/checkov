resource "aws_iam_role" "example_role" {
  name = "example_role"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = "*"
        Resource = "*"
      }
    ]
  })
  assume_role_policy = ""
}

resource "aws_sagemaker_notebook_instance" "fail1" {
  name   = "example-notebook-instance"
  role_arn = aws_iam_role.example_role.arn
  instance_type = ""
}

resource "aws_iam_role" "example_role_restricted" {
  name = "example_role_restricted"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = "s3:ListBucket"
        Resource = "arn:aws:s3:::example-bucket"
      }
    ]
  })
  assume_role_policy = ""
}

resource "aws_sagemaker_notebook_instance" "pass1" {
  name   = "example-notebook-instance-restricted"
  role_arn = aws_iam_role.example_role_restricted.arn
  instance_type = ""
}

resource "aws_iam_role" "example_role_no_policy" {
  name = "example_role_no_policy"
  assume_role_policy = ""
}

resource "aws_sagemaker_notebook_instance" "pass2" {
  name   = "example-notebook-instance-no-policy"
  role_arn = aws_iam_role.example_role_no_policy.arn
  instance_type = ""
}

# Real-world shape: the permission policy lives in aws_iam_role_policy,
# aws_iam_role has no "policy" argument in the AWS provider.
resource "aws_iam_role" "role_policy_admin" {
  name               = "role_policy_admin"
  assume_role_policy = ""
}

resource "aws_iam_role_policy" "admin" {
  name = "admin"
  role = aws_iam_role.role_policy_admin.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect   = "Allow"
        Action   = "*"
        Resource = "*"
      }
    ]
  })
}

resource "aws_sagemaker_notebook_instance" "fail_role_policy" {
  name          = "example-notebook-role-policy"
  role_arn      = aws_iam_role.role_policy_admin.arn
  instance_type = ""
}

resource "aws_iam_role" "role_policy_restricted" {
  name               = "role_policy_restricted"
  assume_role_policy = ""
}

resource "aws_iam_role_policy" "restricted" {
  name = "restricted"
  role = aws_iam_role.role_policy_restricted.id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect   = "Allow"
        Action   = "s3:ListBucket"
        Resource = "arn:aws:s3:::example-bucket"
      }
    ]
  })
}

resource "aws_sagemaker_notebook_instance" "pass_role_policy" {
  name          = "example-notebook-role-policy-restricted"
  role_arn      = aws_iam_role.role_policy_restricted.arn
  instance_type = ""
}

resource "aws_iam_role" "attachment_admin" {
  name               = "attachment_admin"
  assume_role_policy = ""
}

resource "aws_iam_role_policy_attachment" "admin" {
  role       = aws_iam_role.attachment_admin.name
  policy_arn = "arn:aws:iam::aws:policy/AdministratorAccess"
}

resource "aws_sagemaker_notebook_instance" "fail_attachment" {
  name          = "example-notebook-attachment"
  role_arn      = aws_iam_role.attachment_admin.arn
  instance_type = ""
}

resource "aws_iam_role" "inline_admin" {
  name               = "inline_admin"
  assume_role_policy = ""

  inline_policy {
    name = "admin"
    policy = jsonencode({
      Version = "2012-10-17"
      Statement = [
        {
          Effect   = "Allow"
          Action   = "*"
          Resource = "*"
        }
      ]
    })
  }
}

resource "aws_sagemaker_notebook_instance" "fail_inline" {
  name          = "example-notebook-inline"
  role_arn      = aws_iam_role.inline_admin.arn
  instance_type = ""
}
