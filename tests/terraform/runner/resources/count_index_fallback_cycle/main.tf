variable "n8n_domain" {
  type    = string
  default = "n8n.example.com"
}
variable "n8n_proxy_hops" {
  type        = number
  default     = 1
  description = "Proxy hops in front of n8n, e.g. Cloudflare via cloudflare_record.n8n_cname."
}
variable "redis_exporter_image" {
  type    = string
  default = "oliver006/redis_exporter:v1.62.0@sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
}
module "n8n" {
  source               = "./n8n"
  n8n_domain           = var.n8n_domain
  n8n_proxy_hops       = var.n8n_proxy_hops
  redis_exporter_image = var.redis_exporter_image
}
resource "cloudflare_record" "n8n_cname" {
  zone_id = "zone"
  name    = var.n8n_domain
  type    = "CNAME"
  content = module.n8n.alb_hostname
}
