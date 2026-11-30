<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/getlastresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_getLastResponse

Returns last SOAP response

# Description

    string SoapClient::__getLastResponse()

Returns the XML received in the last SOAP response.

> [!NOTE]
> This method works only if the `SoapClient` object was created with the `trace` option set to `true`.

# Parameters

# Return Values

The last SOAP response, as an XML string.

# Examples

<div class="example">

<div class="title">

SoapClient::\_\_getLastResponse() example

</div>

```
<?php
$client = new SoapClient("some.wsdl", array('trace' => 1));
$result = $client->SomeFunction();
echo "Response:\n" . $client->__getLastResponse() . "\n";
?>

    
```

</div>

# See Also

SoapClient::\_\_getLastResponseHeaders, SoapClient::\_\_getLastRequest, SoapClient::\_\_getLastRequestHeaders
