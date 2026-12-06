variable "app_name" {
  description = "Name prefix for Docker resources"
  type        = string
  default     = "student-app-tf"
}

variable "external_port" {
  description = "Host port to expose the application"
  type        = number
  default     = 8081
}

variable "internal_port" {
  description = "Container internal port"
  type        = number
  default     = 5000
}