************ AWS Glue terraform executable **************

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1" # Change to your preferred region
}

resource "aws_iam_role" "glue_role" {
  name = "glue-service-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17",
    Statement = [
      {
        Action = "sts:AssumeRole",
        Principal = {
          Service = "glue.amazonaws.com"
        },
        Effect = "Allow",
        Sid    = ""
      }
    ]
  })
}

resource "aws_iam_role_policy_attachment" "glue_policy" {
  role       = aws_iam_role.glue_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
}

resource "aws_glue_job" "pricing_etl" {
  name     = "daily-pricing-update"
  role_arn = aws_iam_role.glue_role.arn

  command {
    name            = "glueetl"
    script_location = "s3://scripts/pricing_etl.py"
  }

  max_retries         = 1
  glue_version        = "4.0"
  number_of_workers   = 2
  worker_type         = "G.1X"
  execution_property {
    max_concurrent_runs = 1
  }

  default_arguments = {
    "--job-language" = "python"
    "--TempDir"      = "s3://scripts/temp/"
  }
}
