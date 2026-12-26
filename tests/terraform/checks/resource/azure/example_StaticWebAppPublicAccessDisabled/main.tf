resource "azurerm_resource_group" "example" {
  name     = "example-resources"
  location = "West Europe"
}

resource "azurerm_static_web_app" "pass" {
  name                = "example-pass"
  resource_group_name = azurerm_resource_group.example.name
  location            = azurerm_resource_group.example.location
  sku_tier            = "Standard"
  sku_size            = "Standard"

  public_network_access_enabled = false
}

resource "azurerm_static_web_app" "fail" {
  name                = "example-fail"
  resource_group_name = azurerm_resource_group.example.name
  location            = azurerm_resource_group.example.location
  sku_tier            = "Standard"
  sku_size            = "Standard"

  public_network_access_enabled = true
}

resource "azurerm_static_web_app" "fail_default" {
  name                = "example-fail-default"
  resource_group_name = azurerm_resource_group.example.name
  location            = azurerm_resource_group.example.location
}
