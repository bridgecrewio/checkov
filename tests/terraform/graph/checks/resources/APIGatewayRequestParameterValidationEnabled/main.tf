resource "aws_api_gateway_method" "pass" {
  rest_api_id   = aws_api_gateway_rest_api.MyDemoAPI.id
  resource_id   = aws_api_gateway_resource.MyDemoResource.id
  http_method   = "GET"
  authorization = "NONE"
  request_validator_id = "ebd7nsd8b99"
}

resource "aws_api_gateway_method" "fail" {
  rest_api_id   = aws_api_gateway_rest_api.MyDemoAPI.id
  resource_id   = aws_api_gateway_resource.MyDemoResource.id
  http_method   = "GET"
  authorization = "NONE"
}
resource "aws_api_gateway_request_validator" "body" {
  name                  = "body"
  rest_api_id           = aws_api_gateway_rest_api.MyDemoAPI.id
  validate_request_body = true
}

resource "aws_api_gateway_method" "pass_body" {
  rest_api_id          = aws_api_gateway_rest_api.MyDemoAPI.id
  resource_id          = aws_api_gateway_resource.MyDemoResource.id
  http_method          = "POST"
  authorization        = "NONE"
  request_validator_id = aws_api_gateway_request_validator.body.id
}

resource "aws_api_gateway_request_validator" "parameters" {
  name                        = "parameters"
  rest_api_id                 = aws_api_gateway_rest_api.MyDemoAPI.id
  validate_request_parameters = true
}

resource "aws_api_gateway_method" "pass_parameters" {
  rest_api_id          = aws_api_gateway_rest_api.MyDemoAPI.id
  resource_id          = aws_api_gateway_resource.MyDemoResource.id
  http_method          = "GET"
  authorization        = "NONE"
  request_validator_id = aws_api_gateway_request_validator.parameters.id
}

# A validator with both flags false validates nothing.
resource "aws_api_gateway_request_validator" "empty" {
  name                        = "empty"
  rest_api_id                 = aws_api_gateway_rest_api.MyDemoAPI.id
  validate_request_body       = false
  validate_request_parameters = false
}

resource "aws_api_gateway_method" "fail_empty_validator" {
  rest_api_id          = aws_api_gateway_rest_api.MyDemoAPI.id
  resource_id          = aws_api_gateway_resource.MyDemoResource.id
  http_method          = "POST"
  authorization        = "NONE"
  request_validator_id = aws_api_gateway_request_validator.empty.id
}

# Both flags default to false when omitted.
resource "aws_api_gateway_request_validator" "defaults" {
  name        = "defaults"
  rest_api_id = aws_api_gateway_rest_api.MyDemoAPI.id
}

resource "aws_api_gateway_method" "fail_default_validator" {
  rest_api_id          = aws_api_gateway_rest_api.MyDemoAPI.id
  resource_id          = aws_api_gateway_resource.MyDemoResource.id
  http_method          = "POST"
  authorization        = "NONE"
  request_validator_id = aws_api_gateway_request_validator.defaults.id
}
