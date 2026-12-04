resource "azurerm_api_management" "pass" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name
}

resource "azurerm_api_management" "fail" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_backend_ssl30 = true
  }
}

resource "azurerm_api_management" "fail2" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_backend_tls10 = true
  }
}

resource "azurerm_api_management" "fail3" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_frontend_ssl30 = true
  }
}

resource "azurerm_api_management" "fail4" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_frontend_tls10 = true
  }
}

resource "azurerm_api_management" "fail5" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_frontend_tls11 = true
  }
}

resource "azurerm_api_management" "fail6" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_backend_tls11 = true
  }
}

# the same six flags on the azurerm 4.x names

resource "azurerm_api_management" "fail7" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    backend_ssl30_enabled = true
  }
}

resource "azurerm_api_management" "fail8" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    backend_tls10_enabled = true
  }
}

resource "azurerm_api_management" "fail9" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    backend_tls11_enabled = true
  }
}

resource "azurerm_api_management" "fail10" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    frontend_ssl30_enabled = true
  }
}

resource "azurerm_api_management" "fail11" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    frontend_tls10_enabled = true
  }
}

resource "azurerm_api_management" "fail12" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    frontend_tls11_enabled = true
  }
}

# every insecure protocol explicitly off, azurerm 3.x names

resource "azurerm_api_management" "pass2" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_backend_ssl30  = false
    enable_backend_tls10  = false
    enable_backend_tls11  = false
    enable_frontend_ssl30 = false
    enable_frontend_tls10 = false
    enable_frontend_tls11 = false
  }
}

# the same, on the azurerm 4.x names

resource "azurerm_api_management" "pass3" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    backend_ssl30_enabled  = false
    backend_tls10_enabled  = false
    backend_tls11_enabled  = false
    frontend_ssl30_enabled = false
    frontend_tls10_enabled = false
    frontend_tls11_enabled = false
  }
}

# an unresolvable reference is not evidence the protocol is on

resource "azurerm_api_management" "pass4" {
  name                = var.api.name
  location            = var.location
  resource_group_name = var.rg_name
  publisher_name      = var.api.publisher_name
  publisher_email     = var.api.publisher_email
  sku_name            = var.api.sku_name

  security {
    enable_frontend_tls10 = var.legacy_tls
  }
}
