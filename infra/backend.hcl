# Wo Terraform seinen State speichert (keine Geheimnisse, darf ins Git)
resource_group_name  = "tfstate-rg"
storage_account_name = "systemtrackertfstate"
container_name       = "tfstate"
key                  = "systemtracker.tfstate"
