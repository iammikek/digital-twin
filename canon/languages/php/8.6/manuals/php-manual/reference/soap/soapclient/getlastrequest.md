<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/getlastrequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_getLastRequest

Returns last SOAP request

# Description

    string SoapClient::__getLastRequest()

Returns the XML sent in the last SOAP request.

> [!NOTE]
> This method works only if the `SoapClient` object was created with the `trace` option set to `true`.

# Parameters

# Return Values

The last SOAP request, as an XML string.

# Examples

<div class="example">

<div class="title">

SoapClient::\_\_getLastRequest() example

</div>

```
<?php
$client = new SoapClient("some.wsdl", array('trace' => 1));
$result = $client->SomeFunction();
echo "REQUEST:\n" . $client->__getLastRequest() . "\n";
?>

    
```

</div>

# See Also

SoapClient::\_\_getLastRequestHeaders, SoapClient::\_\_getLastResponse, SoapClient::\_\_getLastResponseHeaders
