from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudSqlServerTraceFlag3625On(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure SQL Server database '3625' trace flag is set to 'on'",
            id="CKV_GCP_141",
            database_engine="SQLSERVER",
            flag_name="3625",
            allowed_values=("on",),
        )


check = GoogleCloudSqlServerTraceFlag3625On()
