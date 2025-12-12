variable "container_name" {
  description = "Name of the Docker container"
  type        = string
  default     = "terraform-nginx"
}

variable "external_port" {
  description = "External port for the container"
  type        = number
  default     = 8099
}

variable "image_name" {
  description = "Docker image name"
  type        = string
  default     = "nginx:latest"
}