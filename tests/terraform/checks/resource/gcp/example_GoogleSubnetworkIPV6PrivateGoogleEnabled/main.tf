resource "google_compute_subnetwork" "fail" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  # purpose="INTERNAL_HTTPS_LOAD_BALANCER" if set ignored
  # log_config {
  #   metadata="EXCLUDE_ALL_METADATA"
  # }
  private_ip_google_access   = false
  private_ipv6_google_access = false
}

resource "google_compute_subnetwork" "fail2" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  # purpose="INTERNAL_HTTPS_LOAD_BALANCER" if set ignored
  # log_config {
  #   metadata="EXCLUDE_ALL_METADATA"
  # }
  private_ip_google_access = false
}

resource "google_compute_subnetwork" "unknown" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_ONLY"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  # purpose="INTERNAL_HTTPS_LOAD_BALANCER" if set ignored
  # log_config {
  #   metadata="EXCLUDE_ALL_METADATA"
  # }
  private_ip_google_access = false
}

resource "google_compute_subnetwork" "pass_out" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  # purpose="INTERNAL_HTTPS_LOAD_BALANCER" if set ignored
  # log_config {
  #   metadata="EXCLUDE_ALL_METADATA"
  # }
  private_ip_google_access   = true
  private_ipv6_google_access = "ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE"
}

resource "google_compute_subnetwork" "pass_bidi" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  # purpose="INTERNAL_HTTPS_LOAD_BALANCER" if set ignored
  # log_config {
  #   metadata="EXCLUDE_ALL_METADATA"
  # }
  private_ip_google_access   = true
  private_ipv6_google_access = "ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE"
}


resource "google_compute_subnetwork" "unknown2" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
   purpose="INTERNAL_HTTPS_LOAD_BALANCER"
   log_config {
     metadata="EXCLUDE_ALL_METADATA"
   }
}

resource "google_compute_subnetwork" "unknown3" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  # No stack_type defaults to IPV4_ONLY
  # stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
   purpose="INTERNAL_HTTPS_LOAD_BALANCER"
   log_config {
     metadata="EXCLUDE_ALL_METADATA"
   }
}

resource "google_compute_subnetwork" "unknown4" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "REGIONAL_MANAGED_PROXY"
  role             = "ACTIVE"

}

resource "google_compute_subnetwork" "unknown5" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "GLOBAL_MANAGED_PROXY"
  role             = "ACTIVE"
}

resource "google_compute_subnetwork" "unknown6" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "REGIONAL_MANAGED_PROXY"
  role             = "ACTIVE"
}

resource "google_compute_subnetwork" "unknown7" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "GLOBAL_MANAGED_PROXY"
}

resource "google_compute_subnetwork" "pass_private" {
  name                       = "log-test-subnetwork"
  ip_cidr_range              = "10.2.0.0/16"
  stack_type                 = "IPV4_IPV6"
  ipv6_access_type           = "EXTERNAL"
  region                     = "us-central1"
  network                    = google_compute_network.custom-test.id
  purpose                    = "PRIVATE"
  private_ip_google_access   = true
  private_ipv6_google_access = "ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE"
}

resource "google_compute_subnetwork" "pass_rfc1918" {
  name                       = "log-test-subnetwork"
  ip_cidr_range              = "10.2.0.0/16"
  stack_type                 = "IPV4_IPV6"
  ipv6_access_type           = "EXTERNAL"
  region                     = "us-central1"
  network                    = google_compute_network.custom-test.id
  purpose                    = "PRIVATE_RFC_1918"
  private_ip_google_access   = true
  private_ipv6_google_access = "ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE"
}

resource "google_compute_subnetwork" "fail_null_purpose" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = null
}

resource "google_compute_subnetwork" "unknown_psc" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "PRIVATE_SERVICE_CONNECT"
}

resource "google_compute_subnetwork" "unknown_private_nat" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "PRIVATE_NAT"
}

resource "google_compute_subnetwork" "unknown_peer_migration" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "PEER_MIGRATION"
}

resource "google_compute_subnetwork" "unknown_custom_hardware_link" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "CUSTOM_HARDWARE_LINK"
}

resource "google_compute_subnetwork" "fail_private" {
  name             = "log-test-subnetwork"
  ip_cidr_range    = "10.2.0.0/16"
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "PRIVATE"
}

# unresolved purpose: no value supplied for var.purpose, so the subnet is checked

variable "purpose" {
  type = string
}

resource "google_compute_subnetwork" "unresolved_purpose" {
  name          = "example-unresolved"
  ip_cidr_range = "10.5.0.0/24"
  network       = google_compute_network.custom-test.id
  stack_type       = "IPV4_IPV6"
  ipv6_access_type = "EXTERNAL"
  purpose       = var.purpose
}

# IPV6_ONLY subnets have IPv6 addresses, so they are checked like IPV4_IPV6

resource "google_compute_subnetwork" "pass_ipv6_only_out" {
  name                       = "ipv6-only-subnetwork"
  stack_type                 = "IPV6_ONLY"
  ipv6_access_type           = "INTERNAL"
  region                     = "us-central1"
  network                    = google_compute_network.custom-test.id
  private_ipv6_google_access = "ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE"
}

resource "google_compute_subnetwork" "pass_ipv6_only_bidi" {
  name                       = "ipv6-only-subnetwork"
  stack_type                 = "IPV6_ONLY"
  ipv6_access_type           = "EXTERNAL"
  region                     = "us-central1"
  network                    = google_compute_network.custom-test.id
  purpose                    = "PRIVATE"
  private_ipv6_google_access = "ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE"
}

resource "google_compute_subnetwork" "fail_ipv6_only" {
  name             = "ipv6-only-subnetwork"
  stack_type       = "IPV6_ONLY"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
}

resource "google_compute_subnetwork" "fail_ipv6_only_disabled" {
  name                       = "ipv6-only-subnetwork"
  stack_type                 = "IPV6_ONLY"
  ipv6_access_type           = "INTERNAL"
  region                     = "us-central1"
  network                    = google_compute_network.custom-test.id
  purpose                    = "PRIVATE"
  private_ipv6_google_access = "DISABLE_GOOGLE_ACCESS"
}

resource "google_compute_subnetwork" "unknown_ipv6_only_psc" {
  name             = "ipv6-only-subnetwork"
  stack_type       = "IPV6_ONLY"
  ipv6_access_type = "INTERNAL"
  region           = "us-central1"
  network          = google_compute_network.custom-test.id
  purpose          = "PRIVATE_SERVICE_CONNECT"
}
