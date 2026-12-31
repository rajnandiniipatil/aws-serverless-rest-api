# AWS Serverless REST API

A small REST API using Python on AWS Lambda, exposed through an API Gateway HTTP API and provisioned with Terraform.

## What it creates

- One Lambda function that serves `GET /hello`
- An API Gateway HTTP API route integrated with the Lambda function
- An IAM role and CloudWatch log group for the function

The project creates no AWS resources until you run `terraform apply`.

## Prerequisites

- An AWS account and permission to create the resources listed above
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [Terraform](https://developer.hashicorp.com/terraform/install) 1.5 or later
- Git
- Python 3.12 (only needed to run tests locally)

## 1. Configure AWS access

Use your organization's AWS IAM Identity Center (SSO) if available:

```sh
aws configure sso
aws sso login
```

Otherwise, configure credentials using your organization's recommended method. Avoid using root-account credentials, and never put AWS credentials in this repository.

Confirm which AWS account and identity are active before deploying:

```sh
aws sts get-caller-identity
```

## 2. Get the project

This repository is private, so make sure you are signed in to GitHub and have access before cloning:

```sh
git clone https://github.com/rajnandiniipatil/aws-serverless-rest-api.git
cd aws-serverless-rest-api
```

## 3. Review and deploy

The default AWS region is `us-east-1`. To use another region, add `-var="aws_region=YOUR_REGION"` to each Terraform command below.

```sh
cd terraform
terraform init
terraform plan
```

Review the plan, including the account and region. If it looks right, create the resources:

```sh
terraform apply
```

Terraform asks for confirmation before making changes. Type `yes` only after reviewing the plan. AWS usage may incur charges.

## 4. Call the API

From the `terraform` directory, print the deployed API URL and send a test request:

```sh
terraform output -raw api_url
curl "$(terraform output -raw api_url)/hello?name=Sam"
```

Expected response:

```json
{"message":"Hello, Sam!"}
```

Calling `/hello` without a `name` parameter returns `{"message":"Hello, world!"}`.

## Run the tests locally

From the repository root:

```sh
python -m unittest discover -s tests -v
```

## Remove the AWS resources

When you no longer need the API, run this from the `terraform` directory:

```sh
terraform destroy
```

Review the resources Terraform plans to remove, then confirm. This removes resources managed by this Terraform project from your AWS account.
