output "container_id" {
  description = "ID of the Docker container"
  value       = docker_container.nginx_container.id
}

output "container_name" {
  description = "Name of the Docker container"
  value       = docker_container.nginx_container.name
}

output "image_id" {
  description = "ID of the Docker image"
  value       = docker_image.nginx.image_id
}