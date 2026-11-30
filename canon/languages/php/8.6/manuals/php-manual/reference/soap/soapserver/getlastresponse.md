<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/getlastresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::\_\_getLastResponse

Returns last SOAP response

# Description

    string SoapServer::__getLastResponse()

Returns the XML sent in the last SOAP response.

> [!NOTE]
> This method works only if the `SoapServer` object was created with the `trace` option set to `true`.

# Parameters

# Return Values

The last SOAP response, as an XML string.

# Examples

<div class="example">

<div class="title">

SoapServer::\_\_getLastResponse() example

</div>

```
<?php
$server = new SoapServer("some.wsdl", ["trace" => 1]);
$server->handle();
echo "Response:\n" . $server->__getLastResponse() . "\n";
?>

   
```

</div>
