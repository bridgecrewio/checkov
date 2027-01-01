resource "google_container_registry" "pass1" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_member" "pass1_member" {
  bucket = google_container_registry.pass1.id
  role = "roles/storage.objectViewer"
  member = "user:jason@example.com"
}

resource "google_container_registry" "pass2" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_member" "pass2_member" {
  bucket = google_container_registry.pass2.id
  role = "roles/storage.objectViewer"
  member = "group:my-group@example.com"
}

resource "google_container_registry" "pass3" {
  project  = "my-project"
  location = "US"
}

resource "google_storage_bucket_iam_binding" "pass3_binding" {
  bucket = google_container_registry.pass3.id
  role = "roles/storage.admin"
  members = [
    "user:jane@example.com",
  ]
}

resource "google_container_registry" "pass4" {
  project  = "my-project"
  location = "US"
}

resource "google_storage_bucket_iam_binding" "pass4_binding" {
  bucket = google_container_registry.pass4.id
  role = "roles/storage.admin"
  members = [
    "user:jane@example.com",
    "domain:example.com",
    "group:my-group@example.com",
  ]
}

resource "google_container_registry" "fail1" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_member" "fail1_member" {
  bucket = google_container_registry.fail1.id
  role = "roles/storage.objectViewer"
  member = "allUsers"
}

resource "google_container_registry" "fail2" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_member" "fail2_member" {
  bucket = google_container_registry.fail2.id
  role = "roles/storage.objectViewer"
  member = "allAuthenticatedUsers"
}

resource "google_container_registry" "fail3" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_binding" "fail3_binding" {
  bucket = google_container_registry.fail3.id
  role = "roles/storage.admin"
  members = [
    "allUsers",
  ]
}

resource "google_container_registry" "fail4" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_binding" "fail4_binding" {
  bucket = google_container_registry.fail4.id
  role = "roles/storage.admin"
  members = [
    "allAuthenticatedUsers",
  ]
}

resource "google_container_registry" "fail5" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_binding" "fail5_binding" {
  bucket = google_container_registry.fail5.id
  role = "roles/storage.admin"
  members = [
    "allAuthenticatedUsers",
    "group:my-group@example.com"
  ]
}

resource "google_container_registry" "fail6" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_binding" "fail6_binding" {
  bucket = google_container_registry.fail6.id
  role = "roles/storage.admin"
  members = [
    "group:my-group@example.com",
    "allUsers",
    "user:jason@example.com",
  ]
}

resource "google_container_registry" "fail7" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_binding" "fail7_binding" {
  bucket = google_container_registry.fail7.id
  role = "roles/storage.admin"
  members = [
    "allUsers",
    "group:my-group@example.com",
    "user:jason@example.com",
  ]
}

resource "google_container_registry" "fail8" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_binding" "fail8_binding" {
  bucket = google_container_registry.fail8.id
  role = "roles/storage.admin"
  members = [
    "group:my-group@example.com",
    "user:jason@example.com",
    "allAuthenticatedUsers",
  ]
}

resource "google_container_registry" "pass5" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_policy" "pass5_policy" {
  bucket = google_container_registry.pass5.id
  policy_data = jsonencode({
    bindings = [
      {
        role    = "roles/storage.objectViewer"
        members = ["user:jane@example.com"]
      },
      {
        role    = "roles/storage.admin"
        members = ["group:my-group@example.com"]
      },
    ]
  })
}

resource "google_container_registry" "pass6" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_acl" "pass6_acl" {
  bucket         = google_container_registry.pass6.id
  predefined_acl = "private"
}

resource "google_container_registry" "pass7" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_acl" "pass7_acl" {
  bucket      = google_container_registry.pass7.id
  role_entity = ["READER:user-jane@example.com"]
}

resource "google_container_registry" "fail9" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_policy" "fail9_policy" {
  bucket = google_container_registry.fail9.id
  policy_data = jsonencode({
    bindings = [{
      role    = "roles/storage.objectViewer"
      members = ["allUsers"]
    }]
  })
}

resource "google_container_registry" "fail10" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_iam_policy" "fail10_policy" {
  bucket      = google_container_registry.fail10.id
  policy_data = "{\"bindings\":[{\"role\":\"roles/storage.objectViewer\",\"members\":[\"user:jane@example.com\"]},{\"role\":\"roles/storage.objectViewer\",\"members\":[\"allAuthenticatedUsers\"]}]}"
}

resource "google_container_registry" "fail11" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_acl" "fail11_acl" {
  bucket         = google_container_registry.fail11.id
  predefined_acl = "publicRead"
}

resource "google_container_registry" "fail12" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_acl" "fail12_acl" {
  bucket      = google_container_registry.fail12.id
  role_entity = ["READER:allUsers"]
}

resource "google_container_registry" "fail13" {
  project  = "my-project"
  location = "EU"
}

resource "google_storage_bucket_acl" "fail13_acl" {
  bucket         = google_container_registry.fail13.id
  predefined_acl = "authenticatedRead"
}
