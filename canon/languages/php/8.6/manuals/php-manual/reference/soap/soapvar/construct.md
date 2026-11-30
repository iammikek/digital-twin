<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapvar/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapVar::\_\_construct

SoapVar constructor

# Description

<div data-wrapper="1" role="SoapVar">

public

</div>

<div data-wrapper="1" role="SoapVar">

SoapVar::\_\_construct

</div>

<div data-wrapper="1" role="SoapVar">

mixed

</div>

<div data-wrapper="1" role="SoapVar">

data

</div>

<div data-wrapper="1" role="SoapVar">

int

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

encoding

</div>

<div data-wrapper="1" role="SoapVar">

string

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

typeName

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

string

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

typeNamespace

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

string

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

nodeName

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

string

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

<div data-wrapper="1" role="SoapVar">

nodeNamespace

</div>

<div data-wrapper="1" role="SoapVar">

null

</div>

Constructs a new `SoapVar` object.

# Parameters

`data`  
The data to pass or return.

`encoding`  
The encoding ID, one of the `XSD_*` constants.

`typeName`  
The type name.

`typeNamespace`  
The type namespace.

`nodeName`  
The XML node name.

`nodeNamespace`  
The XML node namespace.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | An instance of `DateTimeInterface` used as the value for an `xsd:dateTime` element, or a similar date and time type, is now serialized to its ISO 8601 representation, instead of being serialized as an empty string. |
| 8.0.3 | `typeName`, `typeNamespace`, `nodeName`,and `nodeNamespace` are nullable now. |

# Examples

<div class="example">

<div class="title">

`SoapVar::__construct` example

</div>

```
<?php

class SOAPStruct
{
    function SOAPStruct($s, $i, $f)
    {
        $this->varString = $s;
        $this->varInt = $i;
        $this->varFloat = $f;
    }
}

$client = new SoapClient(null, [
    'location' => "http://localhost/soap.php",
    'uri'      => "http://test-uri/"
]);
$struct = new SOAPStruct('arg', 34, 325.325);
$soapstruct = new SoapVar($struct, SOAP_ENC_OBJECT, "SOAPStruct", "http://soapinterop.org/xsd");
$client->echoStruct(new SoapParam($soapstruct, "inputStruct"));


    
```

</div>

# See Also

SoapClient::\_\_soapCall, SoapParam::\_\_construct
