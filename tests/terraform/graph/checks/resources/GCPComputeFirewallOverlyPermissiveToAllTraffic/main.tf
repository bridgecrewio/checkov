resource "google_compute_network" "example" {
  name = "example"
  auto_create_subnetworks = false
}

#case1 - PASS - deny protocol
resource "google_compute_firewall" "compute-firewall-ok-1" {
  name    = "compute-firewall-ok-1"
  network = google_compute_network.example.name

  deny {
    protocol = "all"
  }
  source_ranges = ["0.0.0.0/0"]
  disabled = false
}

#case2 - PASS because disabled
resource "google_compute_firewall" "compute-firewall-ok-2" {
  name    = "compute-firewall-ok-2"
  network = google_compute_network.example.name

  allow {
    protocol = "all"
  }
  source_ranges = ["::/0"]
  disabled = true
}

#case3 - PASS
resource "google_compute_firewall" "compute-firewall-ok-3" {
  name    = "compute-firewall-ok-3"
  network = google_compute_network.example.name

  allow {
    protocol = "tcp"
    ports = ["140"]
  }
  source_ranges = ["0.0.0.0", "192.168.2.0"]
  disabled = false
}

#case4 - FAIL
resource "google_compute_firewall" "compute-firewall-not-ok-1" {
  name    = "compute-firewall-not-ok-1"
  network = google_compute_network.example.name

  allow {
    protocol = "all"
  }
  source_ranges = ["::/0"]
  disabled = false
}

#case5 - FAIL
resource "google_compute_firewall" "compute-firewall-not-ok-2" {
  name    = "compute-firewall-not-ok-2"
  network = google_compute_network.example.name

  allow {
    protocol = "all"
  }
  source_ranges = ["0.0.0.0", "192.168.2.0"]
  disabled = false
}

#case6 - FAIL
resource "google_compute_firewall" "compute-firewall-not-ok-3" {
  name    = "compute-firewall-not-ok-3"
  network = google_compute_network.example.name

  allow {
    protocol = "all"
  }
  source_ranges = ["0.0.0.0/0"]
  disabled = false
}

#case7 - FAIL
resource "google_compute_firewall" "compute-firewall-not-ok-4" {
  name    = "compute-firewall-not-ok-4"
  network = google_compute_network.example.name

  allow {
    protocol = "all"
  }
  source_ranges = ["::0"]
  disabled = false
}

# pass - source_ranges is ok
resource "google_compute_firewall" "pass_source_ranges" {
  name        = "pass_source_ranges"
  network     = "foo"
  project     = "foo"
  direction   = "INGRESS"
  disabled    = false
  description = "foo"
  priority    = 0
  allow {
    protocol = "all"
  }
  source_ranges = [
    "10.10.10.10/24",
    "10.11.10.10/24"
  ]
}

# fail - source_ranges is not ok
resource "google_compute_firewall" "fail_source_ranges" {
  name        = "pass_source_ranges"
  network     = "foo"
  project     = "foo"
  direction   = "INGRESS"
  disabled    = false
  description = "foo"
  priority    = 0
  allow {
    protocol = "all"
  }
  source_ranges = [
    "10.10.10.10/24",
    "10.11.10.10/24",
    "0.0.0.0/0"
  ]
}
# fail - no source_ranges, source_tags or source_service_accounts:
# GCP defaults the source to 0.0.0.0/0
resource "google_compute_firewall" "fail_no_source" {
  name    = "fail-no-source"
  network = "foo"
  allow {
    protocol = "all"
  }
}

# fail - an "all" allow block next to a tcp allow block is still unrestricted
resource "google_compute_firewall" "fail_tcp_and_all" {
  name          = "fail-tcp-and-all"
  network       = "foo"
  source_ranges = ["0.0.0.0/0"]
  allow {
    protocol = "tcp"
    ports    = ["22"]
  }
  allow {
    protocol = "all"
  }
}

# pass - source restricted by tag, so no 0.0.0.0/0 default applies
resource "google_compute_firewall" "pass_source_tags" {
  name        = "pass-source-tags"
  network     = "foo"
  source_tags = ["web"]
  allow {
    protocol = "all"
  }
}

# pass - source restricted by service account
resource "google_compute_firewall" "pass_source_service_accounts" {
  name                    = "pass-source-service-accounts"
  network                 = "foo"
  source_service_accounts = ["svc@example.iam.gserviceaccount.com"]
  allow {
    protocol = "all"
  }
}
