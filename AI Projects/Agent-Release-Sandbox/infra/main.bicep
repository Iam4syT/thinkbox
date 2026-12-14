targetScope = 'subscription'

// Empty, fixed-name sandbox resource group. No compute or model endpoint.
resource sandbox 'Microsoft.Resources/resourceGroups@2022-09-01' = {
  name: 'rg-thinkbox-agent-release-sandbox'
  location: 'uksouth'
  tags: {
    environment: 'sandbox'
    purpose: 'fictional-release-rehearsal'
  }
}
output sandboxName string = sandbox.name
