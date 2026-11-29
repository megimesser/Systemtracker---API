variable "prefix" {
  type    = string
  default = "systemtracker"
}

variable "location" {
  type    = string
  default = "germanywestcentral"
}

variable "vm_size" {
  type    = string
  default = "Standard_B2ts_v2"
}

variable "admin_username" {
  type    = string
  default = "azureuser"
}

variable "ssh_public_key_path" {
  type    = string
  default = "~/.ssh/id_ed25519.pub"
}

variable "allowed_ssh_cidr" {
  type = string
}