from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudSqlServerRemoteAccessOff(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure SQL Server database 'remote access' flag is set to 'off'",
            id="CKV_GCP_143",
            database_engine="SQLSERVER",
            flag_name="remote access",
            allowed_values=("off",),
        )


check = GoogleCloudSqlServerRemoteAccessOff()
