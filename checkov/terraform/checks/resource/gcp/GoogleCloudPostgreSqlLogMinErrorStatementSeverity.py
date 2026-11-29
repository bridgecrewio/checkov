from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudPostgreSqlLogMinErrorStatementSeverity(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure GCP PostgreSQL 'log_min_error_statement' flag is set to 'error' or a higher severity",
            id="CKV_GCP_144",
            database_engine="POSTGRES",
            flag_name="log_min_error_statement",
            allowed_values=("error", "log", "fatal", "panic"),
            # when the flag is not set PostgreSQL uses its default of 'error'
            missing_flag_result=CheckResult.PASSED,
            categories=(CheckCategories.LOGGING,),
        )


check = GoogleCloudPostgreSqlLogMinErrorStatementSeverity()
