# Wo Terraform seinen State speichert (keine Geheimnisse, darf ins Git)
# Wo liegt was wie ansible cfg
resource_group_name  = "homelab-rg"
storage_account_name = "homelabsa3"
container_name       = "tfstate"
key                  = "terraform.tfstate"
