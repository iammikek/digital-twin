<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/handle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::handle

Handles a SOAP request

# Description

    void SoapServer::handle([string $request = null])

Processes a SOAP request, calls necessary functions, and sends a response back.

# Parameters

`request`  
The SOAP request. If this argument is omitted, the request is assumed to be in the raw POST data of the HTTP request.

# Return Values

# Changelog

| Version | Description                |
|---------|----------------------------|
| 8.0.0   | `request` is now nullable. |

# Examples

<div class="example">

<div class="title">

`SoapServer::handle` example

</div>

```
<?php
function test($x)
{
    return $x;
}

$server = new SoapServer(null, array('uri' => "http://test-uri/"));
$server->addFunction("test");
$server->handle();
?>

    
```

</div>

# See Also

SoapServer::\_\_construct
