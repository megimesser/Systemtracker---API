# inventory.tf
resource "local_file" "ansible_inventory" {
  content = <<-EOT
    [webservers]
    ${azurerm_public_ip.pip.ip_address}
  EOT
  
  filename = "${path.module}/../ansible/inventory.ini"
}