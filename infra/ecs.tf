resource "aws_ecs_cluster" "main" {
  name = "urine-strip-analyzer-cluster"
}

resource "aws_ecs_task_definition" "fastapi" {
  family                   = "fastapi-task"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = 1024
  memory                   = 2048

  container_definitions = jsonencode([
    {
      name      = "fastapi-container"
      image     = "my-fastapi-image:latest"
      cpu       = 1024
      memory    = 2048
      essential = true
      portMappings = [
        {
          containerPort = 80
          hostPort      = 80
        }
      ]
    }
  ])
}
