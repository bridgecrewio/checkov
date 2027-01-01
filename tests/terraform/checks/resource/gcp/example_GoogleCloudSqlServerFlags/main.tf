# All security flags set correctly
resource "google_sql_database_instance" "pass" {
  database_version = "SQLSERVER_2017_STANDARD"
  name             = "sqlserver-pass"
  region           = "us-central1"

  settings {
    tier = "db-custom-1-4096"

    database_flags {
      name  = "external scripts enabled"
      value = "off"
    }

    database_flags {
      name  = "remote access"
      value = "off"
    }

    database_flags {
      name  = "3625"
      value = "on"
    }

    database_flags {
      name  = "user connections"
      value = "100"
    }

    # "user options" flag is intentionally absent — forbidden flag must not be set
  }
}

# All security flags set incorrectly: wrong values set, forbidden flag present, required flag absent
resource "google_sql_database_instance" "fail" {
  database_version = "SQLSERVER_2017_STANDARD"
  name             = "sqlserver-fail"
  region           = "us-central1"

  settings {
    tier = "db-custom-1-4096"

    database_flags {
      name  = "external scripts enabled"
      value = "on"
    }

    database_flags {
      name  = "remote access"
      value = "on"
    }

    database_flags {
      name  = "3625"
      value = "off"
    }

    database_flags {
      name  = "user options"
      value = "1234"
    }

    # "user connections" flag is intentionally absent — required flag must be set
  }
}
