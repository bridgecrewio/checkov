resource "aws_s3_bucket_acl" "fail_1" {
  bucket = "name"
  access_control_policy {
    grant {
      grantee {
        id   = "52b113e7a2f25102679df27bb0ae12b3f85be6"
        type = "CanonicalUser"
      }
      permission = "READ"
    }
    grant {
      grantee {
        type = "Group"
        uri  = "http://acs.amazonaws.com/groups/global/AuthenticatedUsers"
      }
      permission = "READ_ACP"
    }
    owner {
      id = data.aws_canonical_user_id.current.id
    }
  }
}

resource "aws_s3_bucket_acl" "fail_2" {
  bucket = "name"
  access_control_policy {

    grant {
      grantee {
        type = "Group"
        uri  = "http://acs.amazonaws.com/groups/global/AuthenticatedUsers"
      }
      permission = "READ_ACP"
    }
    owner {
      id = data.aws_canonical_user_id.current.id
    }
  }
}

resource "aws_s3_bucket_acl" "pass" {
  bucket = "name"
  access_control_policy {
    grant {
      grantee {
        id   = "52b113e7a2f25102679df27bb0ae12b3f85be6"
        type = "CanonicalUser"
      }
      permission = "READ"
    }
    owner {
      id = data.aws_canonical_user_id.current.id
    }
  }
}

# fail - canned ACL grants READ to AuthenticatedUsers
resource "aws_s3_bucket_acl" "fail_canned_authenticated_read" {
  bucket = "name"
  acl    = "authenticated-read"
}

# pass - private canned ACL
resource "aws_s3_bucket_acl" "pass_canned_private" {
  bucket = "name"
  acl    = "private"
}

# fail - inline canned ACL grants READ to AuthenticatedUsers
resource "aws_s3_bucket" "fail_inline_canned_authenticated_read" {
  bucket = "example"
  acl    = "authenticated-read"
}

# fail - inline grant gives WRITE_ACP to AuthenticatedUsers
resource "aws_s3_bucket" "fail_inline_grant_authenticated_write_acp" {
  bucket = "example"
  grant {
    type        = "Group"
    uri         = "http://acs.amazonaws.com/groups/global/AuthenticatedUsers"
    permissions = ["WRITE_ACP"]
  }
}

# fail - inline grant gives READ to AuthenticatedUsers alongside a canonical user grant
resource "aws_s3_bucket" "fail_inline_grant_authenticated_read" {
  bucket = "example"
  grant {
    type        = "CanonicalUser"
    id          = "123456789012"
    permissions = ["FULL_CONTROL"]
  }
  grant {
    type        = "Group"
    uri         = "http://acs.amazonaws.com/groups/global/AuthenticatedUsers"
    permissions = ["READ"]
  }
}

# pass - no ACL defined
resource "aws_s3_bucket" "pass_no_acl" {
  bucket = "example"
}

# pass - private inline canned ACL
resource "aws_s3_bucket" "pass_inline_canned_private" {
  bucket = "example"
  acl    = "private"
}

# pass - inline grant to a canonical user only
resource "aws_s3_bucket" "pass_inline_grant_canonical_user" {
  bucket = "example"
  grant {
    type        = "CanonicalUser"
    id          = "123456789012"
    permissions = ["FULL_CONTROL"]
  }
}
