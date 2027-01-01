# Unknown: aws_db_instance with no connection
resource "aws_db_instance" "pass_no_param" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.notexist.name
  apply_immediately    = true
}

# Pass: aws_db_parameter_group with no connection
resource "aws_db_parameter_group" "no_connect" {
  name   = "my-pg"
  family = "db2-ae"

  parameter {
    name  = "db2comm"
    value = "0"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Pass: Postgres with rds.force_ssl set to 1
resource "aws_db_instance" "postgres_pass1" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.postgres_pass.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "postgres_pass" {
  name   = "my-pg"
  family = "postgres13"

  parameter {
    name  = "something_else"
    value = "0"
  }

  parameter {
    name  = "rds.force_ssl"
    value = "1" # Must exist and must be 1
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Fail: Postgres with rds.force_ssl set to 1
resource "aws_db_instance" "postgres_fail1" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.postgres_fail_0.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "postgres_fail_0" {
  name   = "my-pg"
  family = "postgres13"

  parameter {
    name  = "something_else"
    value = "0"
  }

  parameter {
    name  = "rds.force_ssl"
    value = "0" # Must exist and must be 1
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Fail: Postgres with rds.force_ssl set to 1
resource "aws_db_instance" "postgres_fail_missing" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.postgres_fail_missing.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "postgres_fail_missing" {
  name   = "my-pg"
  family = "postgres13"

  parameter {
    name  = "something_else"
    value = "0"
  }

  lifecycle {
    create_before_destroy = true
  }
}


# Pass: Postgres with rds.force_ssl set to 1
resource "aws_db_instance" "pass_other_fam" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.pass_other_fam.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "pass_other_fam" {
  name   = "my-pg"
  family = "other-fam"

  parameter {
    name  = "something_else"
    value = "0"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Fail: mariadb require_secure_transport set to 0
resource "aws_db_instance" "maria_fail_0" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.maria_fail_0.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "maria_fail_0" {
  name   = "my-pg"
  family = "mariadb1"

  parameter {
    name  = "require_secure_transport"
    value = "0"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Pass: mariadb require_secure_transport set to 1
resource "aws_db_instance" "mariadb_pass" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.mariadb_pass.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "mariadb_pass" {
  name   = "my-pg"
  family = "mariadb1"

  parameter {
    name  = "something_else"
    value = "1"
  }

  parameter {
    name  = "require_secure_transport"
    value = "1"
  }

  parameter {
    name  = "something_else2"
    value = "1"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Pass: mariadb require_secure_transport set to 1
resource "aws_db_instance" "mariadb_fail_missing" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.mariadb_fail_missing.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "mariadb_fail_missing" {
  name   = "my-pg"
  family = "mariadb1"

  parameter {
    name  = "something_else"
    value = "1"
  }

  parameter {
    name  = "something_else2"
    value = "1"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Fail: db2 with db2comm set to 0
resource "aws_db_instance" "db2_fail_0" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.db2_fail_0.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "db2_fail_0" {
  name   = "my-pg"
  family = "1db2-ae1"

  parameter {
    name  = "db2comm"
    value = "0"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Pass: db2 with db2comm set to SSL
resource "aws_db_instance" "db2_pass" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.db2_pass.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "db2_pass" {
  name   = "my-pg"
  family = "1db2-ae1"

  parameter {
    name  = "db2comm"
    value = "SSL"
  }

  lifecycle {
    create_before_destroy = true
  }
}

# Fail: db2 with db2comm missing
resource "aws_db_instance" "db2_fail_missing" {
  # other attributes
  parameter_group_name = aws_db_parameter_group.db2_fail_missing.name
  apply_immediately    = true
}

resource "aws_db_parameter_group" "db2_fail_missing" {
  name   = "my-pg"
  family = "1db2-ae1"

  lifecycle {
    create_before_destroy = true
  }
}

# Fail: no parameter group at all, so the default group applies and
# rds.force_ssl is not forced
resource "aws_db_instance" "bare_postgres" {
  engine         = "postgres"
  instance_class = "db.t3.micro"
  username       = "admin"
}

# Fail: PostgreSQL 14 defaults rds.force_ssl to 0
resource "aws_db_instance" "bare_postgres14" {
  engine         = "postgres"
  engine_version = "14.11"
  instance_class = "db.t3.micro"
  username       = "admin"
}

# Pass: PostgreSQL 15+ defaults rds.force_ssl to 1
resource "aws_db_instance" "bare_postgres16" {
  engine         = "postgres"
  engine_version = "16.4"
  instance_class = "db.t3.micro"
  username       = "admin"
}

# Fail: an explicit default parameter group cannot be edited to force SSL
resource "aws_db_instance" "default_pg_mysql" {
  engine               = "mysql"
  instance_class       = "db.t3.micro"
  username             = "admin"
  parameter_group_name = "default.mysql8.0"
}

# Pass: a non-default parameter group outside the graph cannot be verified
resource "aws_db_instance" "external_pg_postgres" {
  engine               = "postgres"
  instance_class       = "db.t3.micro"
  username             = "admin"
  parameter_group_name = "my-external-pg"
}

# Fail: MariaDB 11.4 defaults require_secure_transport to OFF
resource "aws_db_instance" "bare_mariadb114" {
  engine         = "mariadb"
  engine_version = "11.4.5"
  instance_class = "db.t3.micro"
  username       = "admin"
}

# Pass: MariaDB 11.8+ defaults require_secure_transport to ON
resource "aws_db_instance" "bare_mariadb118" {
  engine         = "mariadb"
  engine_version = "11.8.2"
  instance_class = "db.t3.micro"
  username       = "admin"
}

# Fail: SQL Server defaults rds.force_ssl to 0
resource "aws_db_instance" "bare_sqlserver" {
  engine         = "sqlserver-ee"
  instance_class = "db.t3.micro"
  username       = "admin"
}

# Pass: engine not enforced by this check
resource "aws_db_instance" "bare_oracle" {
  engine         = "oracle-ee"
  instance_class = "db.t3.micro"
  username       = "admin"
}
