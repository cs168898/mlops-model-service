# tell terraform to print key details after terraform apply finishes
output "dvc_s3_bucket" {
  value       = aws_s3_bucket.dvc_store.bucket
  description = "s3 bucket name for dvc remote storage"

}

output "ecr_repository_url" {
  value       = aws_ecr_repository.model_api.repository_url
  description = "ecr url for pushing docker images"

}