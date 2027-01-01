resource "google_cloudfunctions_function" "pass" {
  name        = "function-test"
  description = "My function"
  runtime     = "nodejs16"

  available_memory_mb          = 128
  source_archive_bucket        = google_storage_bucket.bucket.name
  source_archive_object        = google_storage_bucket_object.archive.name
  trigger_http                 = true
  https_trigger_security_level = "SECURE_ALWAYS"
  timeout                      = 60
  entry_point                  = "helloGET"
  labels = {
    my-label = "my-label-value"
  }
}

resource "google_cloudfunctions_function" "pass_1" {
  name        = "pubsub-trigger-test"
  description = "My function"
  runtime     = "nodejs16"

  available_memory_mb          = 128
  source_archive_bucket        = google_storage_bucket.bucket.name
  source_archive_object        = google_storage_bucket_object.archive.name
  #event_trigger should not require "https_trigger_security_level"
  event_trigger                {
    event_type = "google.cloud.pubsub.topic.v1.messagePublished"
    resource = "projects/triggering-projects/topics/trigger"
  }
  timeout                      = 60
  entry_point                  = "helloGET"
  labels = {
    my-label = "my-label-value"
  }
}

resource "google_cloudfunctions_function" "pass_2" {
  name        = "pubsub-trigger-test"
  description = "My function"
  runtime     = "nodejs16"

  available_memory_mb          = 128
  source_archive_bucket        = google_storage_bucket.bucket.name
  source_archive_object        = google_storage_bucket_object.archive.name
  #event_trigger should not require "https_trigger_security_level"
  trigger_http                 = false
  timeout                      = 60
  entry_point                  = "helloGET"
  labels = {
    my-label = "my-label-value"
  }
}

resource "google_cloudfunctions_function" "fail_1" {
  name        = "function-test"
  description = "My function"
  runtime     = "nodejs16"

  available_memory_mb          = 128
  source_archive_bucket        = google_storage_bucket.bucket.name
  source_archive_object        = google_storage_bucket_object.archive.name
  trigger_http                 = true
  https_trigger_security_level = "SECURE_OPTIONAL"
  timeout                      = 60
  entry_point                  = "helloGET"
  labels = {
    my-label = "my-label-value"
  }
}

resource "google_cloudfunctions_function" "fail_2" {
  name        = "function-test"
  description = "My function"
  runtime     = "nodejs16"

  available_memory_mb          = 128
  source_archive_bucket        = google_storage_bucket.bucket.name
  source_archive_object        = google_storage_bucket_object.archive.name
  trigger_http                 = true
  timeout                      = 60
  entry_point                  = "helloGET"
  labels = {
    my-label = "my-label-value"
  }
}
resource "google_cloudfunctions_function" "pass_private_invoker" {
  name                         = "pass-private-invoker"
  runtime                      = "nodejs20"
  trigger_http                 = true
  https_trigger_security_level = "SECURE_ALWAYS"
  entry_point                  = "helloGET"
}

resource "google_cloudfunctions_function_iam_member" "pass_private_invoker" {
  cloud_function = google_cloudfunctions_function.pass_private_invoker.name
  role           = "roles/cloudfunctions.invoker"
  member         = "serviceAccount:caller@example.iam.gserviceaccount.com"
}

# SECURE_ALWAYS forces TLS but does not authenticate callers, so a public
# invoker binding still exposes the function.
resource "google_cloudfunctions_function" "fail_public_invoker" {
  name                         = "fail-public-invoker"
  runtime                      = "nodejs20"
  trigger_http                 = true
  https_trigger_security_level = "SECURE_ALWAYS"
  entry_point                  = "helloGET"
}

resource "google_cloudfunctions_function_iam_member" "fail_public_invoker" {
  cloud_function = google_cloudfunctions_function.fail_public_invoker.name
  role           = "roles/cloudfunctions.invoker"
  member         = "allAuthenticatedUsers"
}

resource "google_cloudfunctions2_function" "pass_internal" {
  name     = "pass-internal"
  location = "us-central1"
  build_config {
    runtime     = "nodejs20"
    entry_point = "helloGET"
    source {
      storage_source {
        bucket = "bucket"
        object = "object"
      }
    }
  }
  service_config {
    ingress_settings = "ALLOW_INTERNAL_ONLY"
  }
}

resource "google_cloudfunctions2_function" "fail_allow_all" {
  name     = "fail-allow-all"
  location = "us-central1"
  build_config {
    runtime     = "nodejs20"
    entry_point = "helloGET"
    source {
      storage_source {
        bucket = "bucket"
        object = "object"
      }
    }
  }
  service_config {
    ingress_settings = "ALLOW_ALL"
  }
}

# Ingress defaults to ALLOW_ALL when service_config.ingress_settings is absent.
resource "google_cloudfunctions2_function" "fail_default_ingress" {
  name     = "fail-default-ingress"
  location = "us-central1"
  build_config {
    runtime     = "nodejs20"
    entry_point = "helloGET"
    source {
      storage_source {
        bucket = "bucket"
        object = "object"
      }
    }
  }
}

resource "google_cloudfunctions2_function" "fail_public_invoker" {
  name     = "fail-public-invoker"
  location = "us-central1"
  build_config {
    runtime     = "nodejs20"
    entry_point = "helloGET"
    source {
      storage_source {
        bucket = "bucket"
        object = "object"
      }
    }
  }
  service_config {
    ingress_settings = "ALLOW_INTERNAL_AND_GCLB"
  }
}

resource "google_cloudfunctions2_function_iam_binding" "fail_public_invoker" {
  cloud_function = google_cloudfunctions2_function.fail_public_invoker.name
  role           = "roles/cloudfunctions.invoker"
  members        = ["allUsers"]
}
