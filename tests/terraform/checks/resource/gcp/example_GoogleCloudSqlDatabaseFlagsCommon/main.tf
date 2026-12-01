resource "google_sql_database_instance" "sqlserver_compliant" {
  name             = "sqlserver-compliant"
  database_version = "SQLSERVER_2019_STANDARD"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "user connections"
      value = "100"
    }
    database_flags {
      name  = "3625"
      value = "on"
    }
    database_flags {
      name  = "external scripts enabled"
      value = "off"
    }
    database_flags {
      name  = "remote access"
      value = "off"
    }
  }
}

resource "google_sql_database_instance" "sqlserver_no_flags" {
  name             = "sqlserver-no-flags"
  database_version = "SQLSERVER_2019_STANDARD"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
  }
}

resource "google_sql_database_instance" "sqlserver_bad_values" {
  name             = "sqlserver-bad-values"
  database_version = "SQLSERVER_2019_STANDARD"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "user options"
      value = "16"
    }
    database_flags {
      name  = "3625"
      value = "off"
    }
    database_flags {
      name  = "external scripts enabled"
      value = "on"
    }
    database_flags {
      name  = "remote access"
      value = "on"
    }
  }
}

resource "google_sql_database_instance" "mysql_skip_show_on" {
  name             = "mysql-skip-show-on"
  database_version = "MYSQL_8_0"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "skip_show_database"
      value = "on"
    }
  }
}

resource "google_sql_database_instance" "mysql_skip_show_off" {
  name             = "mysql-skip-show-off"
  database_version = "MYSQL_8_0"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "skip_show_database"
      value = "off"
    }
  }
}

resource "google_sql_database_instance" "mysql_no_flags" {
  name             = "mysql-no-flags"
  database_version = "MYSQL_8_0"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
  }
}

resource "google_sql_database_instance" "postgres_compliant" {
  name             = "postgres-compliant"
  database_version = "POSTGRES_15"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "log_error_verbosity"
      value = "default"
    }
    database_flags {
      name  = "log_min_error_statement"
      value = "error"
    }
    database_flags {
      name  = "log_statement"
      value = "ddl"
    }
  }
}

resource "google_sql_database_instance" "postgres_terse_fatal" {
  name             = "postgres-terse-fatal"
  database_version = "POSTGRES_15"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "log_error_verbosity"
      value = "terse"
    }
    database_flags {
      name  = "log_min_error_statement"
      value = "fatal"
    }
    database_flags {
      name  = "log_statement"
      value = "mod"
    }
  }
}

resource "google_sql_database_instance" "postgres_verbose_warning" {
  name             = "postgres-verbose-warning"
  database_version = "POSTGRES_15"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
    database_flags {
      name  = "log_error_verbosity"
      value = "verbose"
    }
    database_flags {
      name  = "log_min_error_statement"
      value = "warning"
    }
    database_flags {
      name  = "log_statement"
      value = "all"
    }
  }
}

resource "google_sql_database_instance" "postgres_no_flags" {
  name             = "postgres-no-flags"
  database_version = "POSTGRES_15"
  region           = "us-central1"

  settings {
    tier = "db-custom-2-7680"
  }
}
