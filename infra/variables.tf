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
  default     = "cs168898@135582318/mlops-model-service@1489924166"
  description = "GitHub repository in immutable owner@id/repo@id format"
}