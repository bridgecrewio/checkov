from checkov.common.models.enums import CheckCategories
from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudPostgreSqlLogStatementAppropriate(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure GCP PostgreSQL 'log_statement' flag is set to 'ddl' or 'mod'",
            id="CKV_GCP_145",
            database_engine="POSTGRES",
            flag_name="log_statement",
            allowed_values=("ddl", "mod"),
            categories=(CheckCategories.LOGGING,),
        )


check = GoogleCloudPostgreSqlLogStatementAppropriate()
