resource "random_id" "suffix" {
  byte_length = 4
}

# S3 bucket for DVC remote data storage
# outputs something like mlops-model-service-dvc-a1b2c3d4
resource "aws_s3_bucket" "dvc_store" {
  bucket        = "${var.project_name}-dvc-${random_id.suffix.hex}"
  force_destroy = true # Allows clean terraform destroy even if DVC files exist
}

resource "aws_s3_bucket_public_access_block" "dvc_store" {
  bucket                  = aws_s3_bucket.dvc_store.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "dvc_store" {
  bucket = aws_s3_bucket.dvc_store.id
  versioning_configuration {
    status = "Enabled"
  }
}

# amazon ECR repository for docker images
resource "aws_ecr_repository" "model_api" {
  name                 = var.project_name
  image_tag_mutability = "IMMUTABLE"
  force_delete         = true

  image_scanning_configuration {
    scan_on_push = true
  }
}

# finops guardrail: keep only the 5 most recent images
resource "aws_ecr_lifecycle_policy" "model_api" {
  repository = aws_ecr_repository.model_api.name
  policy = jsonencode({
    rules = [{
      rulePriority = 1
      description  = "Keep last 5 images"
      selection = {
        tagStatus   = "any"
        countType   = "imageCountMoreThan"
        countNumber = 5
      }
      action = {
        type = "expire"
      }
    }]
  })
}