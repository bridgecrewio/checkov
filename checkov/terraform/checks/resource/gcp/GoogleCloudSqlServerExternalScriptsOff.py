from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudSqlServerExternalScriptsOff(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure SQL Server database 'external scripts enabled' flag is set to 'off'",
            id="CKV_GCP_142",
            database_engine="SQLSERVER",
            flag_name="external scripts enabled",
            allowed_values=("off",),
        )


check = GoogleCloudSqlServerExternalScriptsOff()
