from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudMySqlSkipShowDatabaseOn(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure MySQL database 'skip_show_database' flag is set to 'on'",
            id="CKV_GCP_138",
            database_engine="MYSQL",
            flag_name="skip_show_database",
            allowed_values=("on",),
        )


check = GoogleCloudMySqlSkipShowDatabaseOn()
