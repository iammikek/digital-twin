<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/getlastrequestheaders.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_getLastRequestHeaders

Returns the SOAP headers from the last request

# Description

    string SoapClient::__getLastRequestHeaders()

Returns the SOAP headers from the last request.

> [!NOTE]
> This function only works if the `SoapClient` object was created with the `trace` option set to `true`.

# Parameters

# Return Values

The last SOAP request headers.

# Examples

<div class="example">

<div class="title">

SoapClient::\_\_getLastRequestHeaders() example

</div>

```
<?php
$client = new SoapClient("some.wsdl", array('trace' => 1));
$result = $client->SomeFunction();
echo "REQUEST HEADERS:\n" . $client->__getLastRequestHeaders() . "\n";
?>

    
```

</div>

# See Also

SoapClient::\_\_getLastResponseHeaders, SoapClient::\_\_getLastRequest, SoapClient::\_\_getLastResponse
