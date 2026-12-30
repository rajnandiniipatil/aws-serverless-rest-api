variable "aws_region" {
  description = "AWS region to deploy into."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Prefix used for AWS resource names."
  type        = string
  default     = "hello-api"

  validation {
    condition     = can(regex("^[a-zA-Z0-9-]{1,32}$", var.project_name))
    error_message = "project_name must be 1-32 letters, numbers, or hyphens."
  }
}
