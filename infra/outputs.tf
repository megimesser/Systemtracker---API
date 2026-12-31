output "resource_group_name" {
  value = data.azurerm_resource_group.rg.name
}

output "public_ip" {
  value = azurerm_public_ip.pip.ip_address
}

output "ssh_command" {
  value = "ssh ${var.admin_username}@${azurerm_public_ip.pip.ip_address}"
}

# Debug-Output um zu sehen was du hast:
output "azurerm_network_interface_public" {
  value = azurerm_network_interface.nic.ip_configuration
}


