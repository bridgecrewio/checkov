resource "azurerm_data_factory" "data_factory_good" {
  name                     = "example"
  location                 = "location"
  resource_group_name      = "group"
  customer_managed_key_id  = "https://example.vault.azure.net/keys/example/1234"
}

resource "azurerm_data_factory" "data_factory_bad" {
  name                = "example"
  location            = "location"
  resource_group_name = "group"
}

resource "azurerm_data_factory" "data_factory_linked_service_only" {
  name                = "example_linked_only"
  location            = "location"
  resource_group_name = "group"
}

resource "azurerm_data_factory_linked_service_key_vault" "factory_linked_service" {
  name                = "example"
  resource_group_name = "example"
  data_factory_name   = azurerm_data_factory.data_factory_linked_service_only.name
  key_vault_id        = "123456"
}