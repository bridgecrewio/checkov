resource "azurerm_resource_group" "example" {
  name     = "example-resources"
  location = "West Europe"
}

resource "azurerm_eventhub_namespace" "pass" {
  name                          = "example-pass"
  location                      = azurerm_resource_group.example.location
  resource_group_name           = azurerm_resource_group.example.name
  sku                           = "Standard"
  capacity                      = 1
  public_network_access_enabled = false
}

resource "azurerm_eventhub_namespace" "fail" {
  name                          = "example-fail"
  location                      = azurerm_resource_group.example.location
  resource_group_name           = azurerm_resource_group.example.name
  sku                           = "Standard"
  capacity                      = 1
  public_network_access_enabled = true
}

resource "azurerm_eventhub_namespace" "fail_default" {
  name                = "example-fail-default"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  sku                 = "Standard"
  capacity            = 1
}
