# AWS Serverless REST API

A small REST API built with Python on AWS Lambda, exposed through API Gateway HTTP API, and provisioned with Terraform.

## Project layout

- `lambda/handler.py` — Lambda entry point for `GET /hello`
- `terraform/` — API Gateway, Lambda, IAM, and CloudWatch resources
- `tests/` — standard-library unit tests for the handler

## Prerequisites

- Terraform >= 1.5
- AWS CLI configured with credentials for a deployable AWS account
- Python 3.12 (for running the function locally and tests)

## Deploy

From the repository root:

```sh
cd terraform
terraform init
terraform plan
terraform apply
```

Terraform prints the API URL after deployment. Call the endpoint:

```sh
curl "$(terraform output -raw api_url)/hello?name=Sam"
```

Expected response:

```json
{"message":"Hello, Sam!"}
```

If no `name` is provided, the response greets `world`.

## Test locally

From the repository root:

```sh
python -m unittest discover -s tests -v
```

## Clean up

To remove the resources created by this project:

```sh
cd terraform
terraform destroy
```

This project does not include credentials or create resources until `terraform apply` is run. Review the plan and expected AWS costs before applying.
