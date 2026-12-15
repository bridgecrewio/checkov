from checkov.common.models.enums import CheckCategories
from checkov.terraform.checks.resource.gcp.AbsGooglePostgresqlDatabaseFlags import AbsGooglePostgresqlDatabaseFlags

FLAG_NAME = 'log_error_verbosity'
FLAG_VALUES = [
    'default',
    'terse'
]


class GoogleCloudPostgreSqlLogErrorVerbosity(AbsGooglePostgresqlDatabaseFlags):
    def __init__(self):
        name = "Ensure GCP PostgreSQL 'log_error_verbosity' flag is set to 'default' or stricter"
        check_id = "CKV_GCP_137"
        supported_resources = ['google_sql_database_instance']
        categories = [CheckCategories.LOGGING]
        super().__init__(
            name=name,
            id=check_id,
            categories=categories,
            supported_resources=supported_resources,
            flag_name=FLAG_NAME,
            flag_values=FLAG_VALUES
        )


check = GoogleCloudPostgreSqlLogErrorVerbosity()
