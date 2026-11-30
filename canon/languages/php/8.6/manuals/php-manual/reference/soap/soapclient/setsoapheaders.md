<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/setsoapheaders.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_setSoapHeaders

Sets SOAP headers for subsequent calls

# Description

    bool SoapClient::__setSoapHeaders([SoapHeader $headers = null])

Defines headers to be sent along with the SOAP requests.

> [!NOTE]
> Calling this method will replace any previous values.

# Parameters

`headers`  
The headers to be set. It could be `SoapHeader` object or array of `SoapHeader` objects. If not specified or set to `null`, the headers will be deleted.

# Return Values

# Examples

<div class="example">

<div class="title">

`SoapClient::__setSoapHeaders` example

</div>

```
<?php

$client = new SoapClient(null, array('location' => "http://localhost/soap.php",
                                     'uri'      => "http://test-uri/"));
$header = new SoapHeader('http://soapinterop.org/echoheader/', 
                            'echoMeStringRequest',
                            'hello world');

$client->__setSoapHeaders($header);

$client->__soapCall("echoVoid", null);
?>

    
```

</div>

<div class="example">

<div class="title">

Set Multiple Headers

</div>

```
<?php

$client = new SoapClient(null, array('location' => "http://localhost/soap.php",
                                     'uri'      => "http://test-uri/"));
$headers = array();

$headers[] = new SoapHeader('http://soapinterop.org/echoheader/', 
                            'echoMeStringRequest',
                            'hello world');

$headers[] = new SoapHeader('http://soapinterop.org/echoheader/', 
                            'echoMeStringRequest',
                            'hello world again');

$client->__setSoapHeaders($headers);

$client->__soapCall("echoVoid", null);
?>

      
```

</div>
