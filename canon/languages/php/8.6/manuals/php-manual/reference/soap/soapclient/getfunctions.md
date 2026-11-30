<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/getfunctions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_getFunctions

Returns list of available SOAP functions

# Description

    array SoapClient::__getFunctions()

Returns an array of functions described in the WSDL for the Web service.

# Parameters

# Return Values

The `array` of SOAP function prototypes, detailing the return type, the function name and parameter types.

# Examples

<div class="example">

<div class="title">

`SoapClient::__getFunctions` example

</div>

```
<?php
$client = new SoapClient('http://soap.amazon.com/schemas3/AmazonWebServices.wsdl');
var_dump($client->__getFunctions());
?>

    
```

    array(26) {
      [0]=>
      string(70) "ProductInfo KeywordSearchRequest(KeywordRequest $KeywordSearchRequest)"
      [1]=>
      string(79) "ProductInfo TextStreamSearchRequest(TextStreamRequest $TextStreamSearchRequest)"
      [2]=>
      string(64) "ProductInfo PowerSearchRequest(PowerRequest $PowerSearchRequest)"
    ...
      [23]=>
      string(107) "ShoppingCart RemoveShoppingCartItemsRequest(RemoveShoppingCartItemsRequest $RemoveShoppingCartItemsRequest)"
      [24]=>
      string(107) "ShoppingCart ModifyShoppingCartItemsRequest(ModifyShoppingCartItemsRequest $ModifyShoppingCartItemsRequest)"
      [25]=>
      string(118) "GetTransactionDetailsResponse GetTransactionDetailsRequest(GetTransactionDetailsRequest $GetTransactionDetailsRequest)"
    }

        

</div>

# See Also

SoapClient::\_\_construct
