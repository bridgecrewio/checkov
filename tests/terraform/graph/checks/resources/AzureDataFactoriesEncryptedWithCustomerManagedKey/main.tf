resource "azurerm_data_factory" "data_factory_good" {
  name                    = "example"
  location                = "location"
  resource_group_name     = "group"
  customer_managed_key_id = "https://example.vault.azure.net/keys/example/0123456789abcdef0123456789abcdef"

  identity {
    type = "SystemAssigned"
  }
}

resource "azurerm_data_factory" "data_factory_bad" {
  name                = "example"
  location            = "location"
  resource_group_name = "group"
}

# A Key Vault linked service only stores linked service secrets. It does not
# encrypt the factory with a customer-managed key, so this must fail.
resource "azurerm_data_factory" "data_factory_bad_linked_service_only" {
  name                = "example"
  location            = "location"
  resource_group_name = "group"
}

resource "azurerm_data_factory_linked_service_key_vault" "factory_bad_linked_service_only" {
  name                = "example"
  resource_group_name = "example"
  data_factory_name   = azurerm_data_factory.data_factory_bad_linked_service_only.name
  key_vault_id        = "123456"
}
