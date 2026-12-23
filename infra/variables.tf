variable "aws_region" {
  type        = string
  default     = "ap-southeast-1"
  description = "AWS region for MLOps infrastructure"
}

variable "project_name" {
  type        = string
  default     = "mlops-model-service"
  description = "Base name for AWS resources"
}

variable "github_repo" {
  type        = string
  default     = "cs168898/mlops-model-services"
  description = "Github repository in owner/repo format allowed to assume the oidc role"
}