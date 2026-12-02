variable "n8n_domain" { type = string }
variable "n8n_proxy_hops" { type = number }
variable "redis_exporter_image" { type = string }
variable "ingress_enabled" {
  type    = bool
  default = true
}
resource "kubernetes_ingress_v1" "n8n" {
  count = var.ingress_enabled ? 1 : 0
  metadata {
    name = "n8n"
    annotations = { "proxy-hops" = tostring(var.n8n_proxy_hops) }
  }
  spec {
    rule {
      host = var.n8n_domain
    }
  }
}
output "alb_hostname" {
  value = kubernetes_ingress_v1.n8n[0].status[0].load_balancer[0].ingress[0].hostname
}
