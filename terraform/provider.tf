variable "aws_region" {
  description = "AWS region for the project infrastructure"
  type        = string
  default     = "ap-south-1"
}

provider "aws" {
  region = var.aws_region
}
