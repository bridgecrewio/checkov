# pass

resource "google_compute_subnetwork" "for_each_pass" {
  for_each = toset(["PRIVATE", "PRIVATE_RFC_1918"])

  name                     = "example-${lower(each.value)}"
  ip_cidr_range            = "10.0.0.0/16"
  network                  = google_compute_network.pike.id
  purpose                  = each.value
  private_ip_google_access = true
}

# fail

resource "google_compute_subnetwork" "for_each_fail" {
  for_each = toset(["PRIVATE", "PRIVATE_RFC_1918"])

  name                     = "example-${lower(each.value)}"
  ip_cidr_range            = "10.0.0.0/16"
  network                  = google_compute_network.pike.id
  purpose                  = each.value
  private_ip_google_access = false
}

# unknown

resource "google_compute_subnetwork" "for_each_unknown" {
  for_each = toset([
    "INTERNAL_HTTPS_LOAD_BALANCER",
    "REGIONAL_MANAGED_PROXY",
    "GLOBAL_MANAGED_PROXY",
    "PRIVATE_SERVICE_CONNECT",
    "PRIVATE_NAT",
    "PEER_MIGRATION",
    "CUSTOM_HARDWARE_LINK",
  ])

  name          = "example-${lower(each.value)}"
  ip_cidr_range = "10.0.0.0/16"
  network       = google_compute_network.pike.id
  purpose       = each.value
}

# unresolved purpose: Checkov can't evaluate these expressions, so the subnet is
# checked (GCP would create a PRIVATE subnet). PSC entries still resolve and are skipped.

locals {
  for_each_lookup_subnets = {
    no_key   = { cidr = "10.3.0.0/24" }
    null_key = { cidr = "10.3.1.0/24", purpose = null }
    psc      = { cidr = "10.3.2.0/24", purpose = "PRIVATE_SERVICE_CONNECT" }
  }
}

resource "google_compute_subnetwork" "for_each_lookup" {
  for_each = local.for_each_lookup_subnets

  name          = "example-${each.key}"
  ip_cidr_range = each.value.cidr
  network       = google_compute_network.pike.id
  purpose       = lookup(each.value, "purpose", null)
  private_ip_google_access = false
}

variable "for_each_typed_subnets" {
  type = map(object({
    cidr    = string
    purpose = optional(string)
  }))
  default = {
    unset = { cidr = "10.4.0.0/24" }
    psc   = { cidr = "10.4.1.0/24", purpose = "PRIVATE_SERVICE_CONNECT" }
  }
}

resource "google_compute_subnetwork" "for_each_typed" {
  for_each = var.for_each_typed_subnets

  name          = "example-${each.key}"
  ip_cidr_range = each.value.cidr
  network       = google_compute_network.pike.id
  purpose       = each.value.purpose
  private_ip_google_access = false
}
