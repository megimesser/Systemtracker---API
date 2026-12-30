# Erzeugt ein Ansible-Inventory für die Azure-VM
resource "local_file" "ansible_inventory" {
  filename        = "${path.module}/../ansible/inventory/azure.ini"
  file_permission = "0644"
  content         = <<-EOT
    [webservers]
    azure-vm ansible_host=${azurerm_public_ip.pip.ip_address} ansible_user=${var.admin_username} ansible_ssh_private_key_file=~/.ssh/thinkcenter
  EOT
}
