terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

# Resource 1: Build image from the project's Dockerfile
resource "docker_image" "app" {
  name = "${var.app_name}:latest"

  build {
    context    = ".."          # project root containing Dockerfile
    dockerfile = "Dockerfile"
  }

  keep_locally = true
}

# Resource 2: Run the container
resource "docker_container" "app" {
  name  = "${var.app_name}-container"
  image = docker_image.app.image_id

  ports {
    internal = var.internal_port
    external = var.external_port
  }

  env = [
    "FLASK_ENV=production"
  ]

  restart = "unless-stopped"
}