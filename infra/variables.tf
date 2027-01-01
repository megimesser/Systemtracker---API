variable "prefix" {
  type    = string
  default = "homelab"
}


variable "location" {
  type    = string
  default = "germanywestcentral"
}

variable "vm_size" {
  type    = string
  default = "Standard_D2alds_v6"
}

variable "admin_username" {
  type    = string
  default = "azureuser"
}

variable "ssh_public_key_path" {
  type    = string
  default = "~/.ssh/thinkcenter.pub"
}

variable "allowed_ssh_cidr" {
  type = string
}