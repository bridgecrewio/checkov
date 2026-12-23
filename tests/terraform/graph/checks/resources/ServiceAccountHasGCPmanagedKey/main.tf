resource "google_service_account" "account" {
  account_id = "dev-foo-account"
}

# GCP-generated user-managed key: the private key is stored in Terraform state.
resource "google_service_account_key" "account_generated" {
  service_account_id = google_service_account.account.name
}

resource "google_service_account_key" "account_bad" {
  service_account_id = google_service_account.account.name
  public_key_data = "foo"
}
