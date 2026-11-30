<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapheader/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapHeader::\_\_construct

SoapHeader constructor

# Description

<div data-wrapper="1" role="SoapHeader">

public

</div>

<div data-wrapper="1" role="SoapHeader">

SoapHeader::\_\_construct

</div>

<div data-wrapper="1" role="SoapHeader">

string

</div>

<div data-wrapper="1" role="SoapHeader">

namespace

</div>

<div data-wrapper="1" role="SoapHeader">

string

</div>

<div data-wrapper="1" role="SoapHeader">

name

</div>

<div data-wrapper="1" role="SoapHeader">

mixed

</div>

<div data-wrapper="1" role="SoapHeader">

data

</div>

<div data-wrapper="1" role="SoapHeader">

bool

</div>

<div data-wrapper="1" role="SoapHeader">

mustunderstand

</div>

<div data-wrapper="1" role="SoapHeader">

string

</div>

<div data-wrapper="1" role="SoapHeader">

actor

</div>

Constructs a new SoapHeader object.

# Parameters

`namespace`  
The namespace of the SOAP header element.

`name`  
The name of the SoapHeader object.

`data`  
A SOAP header's content. It can be a PHP value or a `SoapVar` object.

`mustUnderstand`  
Value of the `mustUnderstand` attribute of the SOAP header element.

`actor`  
Value of the `actor` attribute of the SOAP header element.

# Examples

<div class="example">

<div class="title">

`SoapHeader::__construct` example

</div>

```
<?php
$client = new SoapClient(null, array('location' => "http://localhost/soap.php",
                                     'uri'      => "http://test-uri/"));
$client->__soapCall("echoVoid", null, null,
                new SoapHeader('http://soapinterop.org/echoheader/',
                               'echoMeStringRequest',
                               'hello world'));
?>

    
```

</div>

# See Also

SoapClient::\_\_soapCall, SoapVar::\_\_construct, SoapParam::\_\_construct, SoapServer::addSoapHeader
