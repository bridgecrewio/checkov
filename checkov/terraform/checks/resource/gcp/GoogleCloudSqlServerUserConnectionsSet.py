from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudSqlServerUserConnectionsSet(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure SQL Server database 'user connections' flag is set",
            id="CKV_GCP_139",
            database_engine="SQLSERVER",
            flag_name="user connections",
        )


check = GoogleCloudSqlServerUserConnectionsSet()
