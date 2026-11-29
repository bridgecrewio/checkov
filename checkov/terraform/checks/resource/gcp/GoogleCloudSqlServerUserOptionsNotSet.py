from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.gcp.AbsGoogleCloudSqlDatabaseFlag import AbsGoogleCloudSqlDatabaseFlag


class GoogleCloudSqlServerUserOptionsNotSet(AbsGoogleCloudSqlDatabaseFlag):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure SQL Server database 'user options' flag is not set",
            id="CKV_GCP_140",
            database_engine="SQLSERVER",
            flag_name="user options",
            forbidden=True,
            missing_flag_result=CheckResult.PASSED,
        )


check = GoogleCloudSqlServerUserOptionsNotSet()
