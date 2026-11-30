<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/setlocation.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_setLocation

Sets the location of the Web service to use

# Description

    string SoapClient::__setLocation([string $location = null])

Sets the endpoint URL that will be touched by following SOAP requests. This is equivalent to specifying the `location` option when constructing the SoapClient.

> [!NOTE]
> Calling this method is optional. The SoapClient uses the endpoint from the WSDL file by default.

# Parameters

`location`  
The new endpoint URL.

# Return Values

The old endpoint URL.

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.3   | `location` is nullable now. |

# Examples

<div class="example">

<div class="title">

`SoapClient::__setLocation` example

</div>

```
<?php
$client = new SoapClient('http://example.com/webservice.php?wsdl');

$client->__setLocation('http://www.somethirdparty.com');

$old_location = $client->__setLocation(); // unsets the location option

echo $old_location;

?>

    
```

    http://www.somethirdparty.com

        

</div>

# See Also

SoapClient::\_\_construct
