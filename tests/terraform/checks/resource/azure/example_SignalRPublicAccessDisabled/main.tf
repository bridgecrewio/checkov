resource "azurerm_signalr_service" "pass" {
  name                          = "signalr-pass"
  location                      = "eastus"
  resource_group_name           = "rg-example"
  sku {
    name     = "Standard_S1"
    capacity = 1
  }
  public_network_access_enabled = false
}

resource "azurerm_signalr_service" "fail" {
  name                          = "signalr-fail"
  location                      = "eastus"
  resource_group_name           = "rg-example"
  sku {
    name     = "Standard_S1"
    capacity = 1
  }
  public_network_access_enabled = true
}

resource "azurerm_signalr_service" "default_fail" {
  name                = "signalr-default"
  location            = "eastus"
  resource_group_name = "rg-example"
  sku {
    name     = "Standard_S1"
    capacity = 1
  }
}
