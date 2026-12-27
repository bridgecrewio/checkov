# Probes are checked on DaemonSet, StatefulSet and ReplicationController containers.
# Jobs, CronJobs and init containers run to completion and do not need probes.

resource "kubernetes_daemonset" "pass_workload" {
  metadata {
    name = "pass-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_daemonset" "fail_workload" {
  metadata {
    name = "fail-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_daemon_set_v1" "pass_workload" {
  metadata {
    name = "pass-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_daemon_set_v1" "fail_workload" {
  metadata {
    name = "fail-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_stateful_set" "pass_workload" {
  metadata {
    name = "pass-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_stateful_set" "fail_workload" {
  metadata {
    name = "fail-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_stateful_set_v1" "pass_workload" {
  metadata {
    name = "pass-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_stateful_set_v1" "fail_workload" {
  metadata {
    name = "fail-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_replication_controller" "pass_workload" {
  metadata {
    name = "pass-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_replication_controller" "fail_workload" {
  metadata {
    name = "fail-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_replication_controller_v1" "pass_workload" {
  metadata {
    name = "pass-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_replication_controller_v1" "fail_workload" {
  metadata {
    name = "fail-workload"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_pod" "fail_second_container" {
  metadata {
    name = "fail-second-container"
  }

  spec {
    container {
      name  = "app"
      image = "nginx:1.25.3"
      readiness_probe {
        http_get {
          path = "/healthz"
          port = 8080
        }
      }
    }

    container {
      name  = "sidecar"
      image = "nginx:1.25.3"
    }
  }
}

resource "kubernetes_deployment" "fail_second_container" {
  metadata {
    name = "fail-second-container"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }

        container {
          name  = "sidecar"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_pod" "pass_init_container_without_probe" {
  metadata {
    name = "pass-init-container-without-probe"
  }

  spec {
    container {
      name  = "app"
      image = "nginx:1.25.3"
      readiness_probe {
        http_get {
          path = "/healthz"
          port = 8080
        }
      }
    }

    init_container {
      name  = "init"
      image = "nginx:1.25.3"
    }
  }
}

resource "kubernetes_stateful_set" "pass_init_container_without_probe" {
  metadata {
    name = "pass-init-container-without-probe"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          readiness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
          }
        }

        init_container {
          name  = "init"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_job" "job_without_probe" {
  metadata {
    name = "job-without-probe"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_job_v1" "job_without_probe" {
  metadata {
    name = "job-without-probe"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
        }
      }
    }
  }
}

resource "kubernetes_cron_job" "job_without_probe" {
  metadata {
    name = "job-without-probe"
  }

  spec {
    schedule = "0 0 * * *"

    job_template {
      metadata {}
      spec {
        template {
          metadata {}
          spec {
            container {
              name  = "app"
              image = "nginx:1.25.3"
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_cron_job_v1" "job_without_probe" {
  metadata {
    name = "job-without-probe"
  }

  spec {
    schedule = "0 0 * * *"

    job_template {
      metadata {}
      spec {
        template {
          metadata {}
          spec {
            container {
              name  = "app"
              image = "nginx:1.25.3"
            }
          }
        }
      }
    }
  }
}
