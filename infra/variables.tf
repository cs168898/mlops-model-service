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