# FAIL - v5.0 is EOL
resource "azurerm_app_service" "fail1" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    dotnet_framework_version = "v5.0"
    scm_type                 = "someValue"
    }
  }

# FAIL - v6.0 is EOL as of November 2024
resource "azurerm_app_service" "fail2" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    dotnet_framework_version = "v6.0"
    scm_type                 = "someValue"
    }
  }

# FAIL - v8.0 is EOL (not latest)
resource "azurerm_app_service" "fail3" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    dotnet_framework_version = "v8.0"
    scm_type                 = "someValue"
    }
  }

# FAIL - v9.0 is EOL (not latest)
resource "azurerm_app_service" "fail4" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    dotnet_framework_version = "v9.0"
    scm_type                 = "someValue"
    }
  }

# PASS - v10.0 is the latest version
resource "azurerm_app_service" "pass1" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    dotnet_framework_version = "v10.0"
    scm_type                 = "someValue"
    }
  }

# PASS - v11.0 is the latest version
resource "azurerm_app_service" "pass2" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    dotnet_framework_version = "v11.0"
    scm_type                 = "someValue"
    }
  }

# IGNORE - uses Java, not .NET
resource "azurerm_app_service" "ignore" {
  name                = "example-app-service"
  location            = azurerm_resource_group.example.location
  resource_group_name = azurerm_resource_group.example.name
  app_service_plan_id = azurerm_app_service_plan.example.id
  https_only          = true
  site_config {
    java_version = "11"
    java_container = "Tomcat"
    java_container_version = 10.0
    http2_enabled = true
    ftps_state ="FtpsOnly"
    }
  }

# FAIL - v8.0 is EOL (not latest)
resource "azurerm_windows_web_app" "fail3" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
    application_stack {
      dotnet_version = "v8.0"
    }
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}

# FAIL - v9.0 is EOL (not latest)
resource "azurerm_windows_web_app" "fail4" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
    application_stack {
      dotnet_version = "v9.0"
    }
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}

# PASS - v10.0 via application_stack
resource "azurerm_windows_web_app" "pass1" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
    application_stack {
      dotnet_version = "v10.0"
    }
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}

# PASS - v11.0 via application_stack
resource "azurerm_windows_web_app" "pass2" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
    application_stack {
      dotnet_version = "v11.0"
    }
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}

# FAIL - v2.0 is EOL
resource "azurerm_windows_web_app" "fail1" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
    application_stack {
      dotnet_version = "v2.0"
    }
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}

# FAIL - v6.0 is EOL via application_stack
resource "azurerm_windows_web_app" "fail2" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
    application_stack {
      dotnet_version = "v6.0"
    }
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}

# IGNORE - no dotnet version specified
resource "azurerm_windows_web_app" "ignore" {
  #checkov:skip=CKV_AZURE_16: AD might not be required
  name                = var.name
  location            = var.location
  resource_group_name = var.rg_name
  service_plan_id     = var.service_plan_id

  https_only = true
  logs {
    detailed_error_messages = true
    failed_request_tracing  = true
    http_logs {
      file_system {
        retention_in_days = 4
        retention_in_mb   = 25
      }

    }
  }

  storage_account {
    name         = var.storage.name
    type         = var.storage.store_type
    account_name = var.storage.account_name
    share_name   = var.storage.share_name
    access_key   = var.storage.access_key
    mount_path   = var.storage.mount_path
  }

  site_config {
    ftps_state        = "FtpsOnly"
    http2_enabled     = true
    health_check_path = var.health_check_path
  }


  client_certificate_enabled = true

  auth_settings {
    enabled = true
  }

  identity {
    type = "SystemAssigned"
  }
}
