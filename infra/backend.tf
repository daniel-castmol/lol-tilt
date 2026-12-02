terraform {
  backend "s3" {
    bucket       = "dcastillo-tfstate-959512620326"
    key          = "lol-tilt/infra.tfstate"   # path inside bucket; one key per stack
    region       = "us-east-2"
    use_lockfile = true   # native S3 locking, Terraform >= 1.10
  }
}
