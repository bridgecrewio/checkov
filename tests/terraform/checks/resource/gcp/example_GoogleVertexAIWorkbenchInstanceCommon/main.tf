resource "google_workbench_instance" "compliant" {
  name     = "compliant"
  location = "us-central1-a"

  gce_setup {
    machine_type = "e2-standard-4"

    shielded_instance_config {
      enable_vtpm = true
      enable_secure_boot = true
      enable_integrity_monitoring = true
    }

    metadata = {
      "notebook-disable-root" = "true"
      "notebook-upgrade-schedule" = "00 19 * * MON"
    }
  }
}

resource "google_workbench_instance" "shielded_disabled" {
  name     = "shielded-disabled"
  location = "us-central1-a"

  gce_setup {
    machine_type = "e2-standard-4"

    shielded_instance_config {
      enable_vtpm = false
      enable_secure_boot = false
      enable_integrity_monitoring = false
    }

    metadata = {
      "notebook-disable-root" = "false"
    }
  }
}

resource "google_workbench_instance" "defaults" {
  name     = "defaults"
  location = "us-central1-a"

  gce_setup {
    machine_type = "e2-standard-4"
  }
}

resource "google_workbench_instance" "single_user" {
  name     = "single-user"
  location = "us-central1-a"

  gce_setup {
    machine_type = "e2-standard-4"

    metadata = {
      "proxy-mode" = "mail"
      "proxy-user-mail" = "user@example.com"
    }
  }
}
