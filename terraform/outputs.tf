output "container_name" {
  description = "Name of the running container"
  value       = docker_container.app.name
}

output "app_url" {
  description = "URL to access the application"
  value       = "http://localhost:${var.external_port}"
}

output "image_id" {
  description = "ID of the built Docker image"
  value       = docker_image.app.image_id
}