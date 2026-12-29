resource "aws_ecs_task_definition" "enabled_then_disabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-enabled"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "ENABLED"
    }
  }

  volume {
    name = "efs-disabled"
    efs_volume_configuration {
      file_system_id     = "fs-22222222"
      transit_encryption = "DISABLED"
    }
  }
}

resource "aws_ecs_task_definition" "disabled_then_enabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-disabled"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "DISABLED"
    }
  }

  volume {
    name = "efs-enabled"
    efs_volume_configuration {
      file_system_id     = "fs-22222222"
      transit_encryption = "ENABLED"
    }
  }
}

resource "aws_ecs_task_definition" "enabled_then_enabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-enabled-1"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "ENABLED"
    }
  }

  volume {
    name = "efs-enabled-2"
    efs_volume_configuration {
      file_system_id     = "fs-22222222"
      transit_encryption = "ENABLED"
    }
  }
}

resource "aws_ecs_task_definition" "disabled_then_disabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-disabled-1"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "DISABLED"
    }
  }

  volume {
    name = "efs-disabled-2"
    efs_volume_configuration {
      file_system_id     = "fs-22222222"
      transit_encryption = "DISABLED"
    }
  }
}

resource "aws_ecs_task_definition" "enabled_then_omitted" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-enabled"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "ENABLED"
    }
  }

  volume {
    name = "efs-omitted"
    efs_volume_configuration {
      file_system_id = "fs-22222222"
    }
  }
}

resource "aws_ecs_task_definition" "non_efs_then_enabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "host-storage"
  }

  volume {
    name = "efs-enabled"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "ENABLED"
    }
  }
}

resource "aws_ecs_task_definition" "non_efs_then_disabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "host-storage"
  }

  volume {
    name = "efs-disabled"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "DISABLED"
    }
  }
}

resource "aws_ecs_task_definition" "enabled_then_non_efs_then_omitted" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-enabled"
    efs_volume_configuration {
      file_system_id     = "fs-11111111"
      transit_encryption = "ENABLED"
    }
  }

  volume {
    name = "host-storage"
  }

  volume {
    name = "efs-omitted"
    efs_volume_configuration {
      file_system_id = "fs-22222222"
    }
  }
}

resource "aws_ecs_task_definition" "omitted_then_non_efs_then_enabled" {
  family                   = "service"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"
  memory                   = "512"
  container_definitions = jsonencode([
    {
      name      = "app"
      image     = "nginx:latest"
      essential = true
    }
  ])

  volume {
    name = "efs-omitted"
    efs_volume_configuration {
      file_system_id = "fs-11111111"
    }
  }

  volume {
    name = "host-storage"
  }

  volume {
    name = "efs-enabled"
    efs_volume_configuration {
      file_system_id     = "fs-22222222"
      transit_encryption = "ENABLED"
    }
  }
}
