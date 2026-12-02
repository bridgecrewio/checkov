resource "kubernetes_deployment_v1" "redis_exporter" {
  count = 1
  metadata {
    name      = "redis-exporter"
    namespace = "monitoring"
  }
  spec {
    replicas = 1
    selector {
      match_labels = { app = "redis-exporter" }
    }
    template {
      metadata {
        labels = { app = "redis-exporter" }
      }
      spec {
        container {
          name              = "redis-exporter"
          image             = var.redis_exporter_image
          image_pull_policy = "Always"
          resources {
            requests = { cpu = "10m", memory = "32Mi" }
            limits   = { cpu = "100m", memory = "64Mi" }
          }
          liveness_probe {
            http_get {
              path = "/metrics"
              port = 9121
            }
          }
          readiness_probe {
            http_get {
              path = "/metrics"
              port = 9121
            }
          }
          security_context {
            read_only_root_filesystem = true
            capabilities {
              drop = ["ALL"]
            }
          }
        }
      }
    }
  }
}
