resource "google_compute_firewall" "fail_53" {
  name    = "fail-53"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["53"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_445" {
  name    = "fail-445"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["445"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_27017" {
  name    = "fail-27017"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["27017"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_139" {
  name    = "fail-139"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["139"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_1521" {
  name    = "fail-1521"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["1521"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_110" {
  name    = "fail-110"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["110"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_5432" {
  name    = "fail-5432"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["5432"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_25" {
  name    = "fail-25"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["25"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_23" {
  name    = "fail-23"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["23"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_all_ports_range" {
  name    = "fail-all-ports-range"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["0-65535"]
  }

  source_ranges = ["0.0.0.0/0"]
}

resource "google_compute_firewall" "fail_low_ports_range" {
  name    = "fail-low-ports-range"
  network = "example-network"

  allow {
    protocol = "udp"
    ports    = ["1-1000"]
  }

  source_ranges = ["10.0.0.0/8", "0.0.0.0/0"]
}

resource "google_compute_firewall" "pass_restricted_source" {
  name    = "pass-restricted-source"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["0-65535"]
  }

  source_ranges = ["10.0.0.0/8"]
}

resource "google_compute_firewall" "pass_unlisted_port" {
  name    = "pass-unlisted-port"
  network = "example-network"

  allow {
    protocol = "tcp"
    ports    = ["8443"]
  }

  source_ranges = ["0.0.0.0/0"]
}
