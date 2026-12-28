# A second container or an init container without a CPU limit must fail the workload.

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
          resources {
            limits = {
              cpu = "0.5"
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
          resources {
            limits = {
              cpu = "0.5"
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
          resources {
            limits = {
              cpu = "0.5"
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
          resources {
            limits = {
              cpu = "0.5"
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
          resources {
            limits = {
              cpu = "0.5"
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
          resources {
            limits = {
              cpu = "0.5"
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

resource "kubernetes_job" "pass_workload" {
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
          resources {
            limits = {
              cpu = "0.5"
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_job" "fail_workload" {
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

resource "kubernetes_job_v1" "pass_workload" {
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
          resources {
            limits = {
              cpu = "0.5"
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_job_v1" "fail_workload" {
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

resource "kubernetes_cron_job" "pass_workload" {
  metadata {
    name = "pass-workload"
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
              resources {
                limits = {
                  cpu = "0.5"
                }
              }
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_cron_job" "fail_workload" {
  metadata {
    name = "fail-workload"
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

resource "kubernetes_cron_job_v1" "pass_workload" {
  metadata {
    name = "pass-workload"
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
              resources {
                limits = {
                  cpu = "0.5"
                }
              }
            }
          }
        }
      }
    }
  }
}

resource "kubernetes_cron_job_v1" "fail_workload" {
  metadata {
    name = "fail-workload"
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

resource "kubernetes_pod" "fail_second_container" {
  metadata {
    name = "fail-second-container"
  }

  spec {
    container {
      name  = "app"
      image = "nginx:1.25.3"
      resources {
        limits = {
          cpu = "0.5"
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
          resources {
            limits = {
              cpu = "0.5"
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

resource "kubernetes_pod_v1" "fail_init_container" {
  metadata {
    name = "fail-init-container"
  }

  spec {
    container {
      name  = "app"
      image = "nginx:1.25.3"
      resources {
        limits = {
          cpu = "0.5"
        }
      }
    }

    init_container {
      name  = "init"
      image = "nginx:1.25.3"
    }
  }
}

resource "kubernetes_job_v1" "fail_init_container" {
  metadata {
    name = "fail-init-container"
  }

  spec {
    template {
      metadata {}
      spec {
        container {
          name  = "app"
          image = "nginx:1.25.3"
          resources {
            limits = {
              cpu = "0.5"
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
