param location string
param appServicePrincipals string[]
param allowedPorts int[] = [
  443
  8443
]
param subnetGroups string[][]

@secure()
param password string = 'secret'

resource storageAccount 'Microsoft.Storage/storageAccounts@2021-02-01' = {
  name: 'examplestorage'
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    supportsHttpsTrafficOnly: false
  }
}

output principals string[] = appServicePrincipals
