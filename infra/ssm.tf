
resource "aws_ssm_parameter" "riot_api_key" {
  name        = "/lol-tilt/riot-api-key"
  description = "Riot personal API key, value set manually via CLI"
  type        = "SecureString"
  value       = "placeholder-set-me-via-cli"

  lifecycle {
    ignore_changes = [value] # terraform never touches or reads back the real value
  }
}