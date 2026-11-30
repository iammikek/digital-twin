<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/getlastresponseheaders.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_getLastResponseHeaders

Returns the SOAP headers from the last response

# Description

    string SoapClient::__getLastResponseHeaders()

Returns the SOAP headers from the last response.

> [!NOTE]
> This function only works if the `SoapClient` object was created with the `trace` option set to `true`.

# Parameters

# Return Values

The last SOAP response headers.

# Examples

<div class="example">

<div class="title">

SoapClient::\_\_getLastResponse() example

</div>

```
<?php
$client = new SoapClient("some.wsdl", array('trace' => 1));
$result = $client->SomeFunction();
echo "RESPONSE HEADERS:\n" . $client->__getLastResponseHeaders() . "\n";
?>

    
```

</div>

# See Also

SoapClient::\_\_getLastRequestHeaders, SoapClient::\_\_getLastRequest, SoapClient::\_\_getLastResponse
