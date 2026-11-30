<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapfault/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapFault::\_\_construct

SoapFault constructor

# Description

<div data-wrapper="1" role="SoapFault">

public

</div>

<div data-wrapper="1" role="SoapFault">

SoapFault::\_\_construct

</div>

<div data-wrapper="1" role="SoapFault">

array

</div>

<div data-wrapper="1" role="SoapFault">

string

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

code

</div>

<div data-wrapper="1" role="SoapFault">

string

</div>

<div data-wrapper="1" role="SoapFault">

string

</div>

<div data-wrapper="1" role="SoapFault">

string

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

actor

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

mixed

</div>

<div data-wrapper="1" role="SoapFault">

details

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

string

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

name

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

mixed

</div>

<div data-wrapper="1" role="SoapFault">

headerFault

</div>

<div data-wrapper="1" role="SoapFault">

null

</div>

<div data-wrapper="1" role="SoapFault">

string

</div>

<div data-wrapper="1" role="SoapFault">

lang

</div>

<div data-wrapper="1" role="SoapFault">

""

</div>

This class is used to send SOAP fault responses from the PHP handler. `code`, `string`, `actor` and `details` are standard elements of a SOAP Fault.

# Parameters

`code`  
The error code of the `SoapFault`.

`string`  
The error message of the `SoapFault`.

`actor`  
A string identifying the actor that caused the error.

`details`  
More details about the cause of the error.

`name`  
Can be used to select the proper fault encoding from WSDL.

`headerFault`  
Can be used during SOAP header handling to report an error in the response header.

`lang`  
The human language that the SoapFault is written in. This is only used for SOAP version 1.2.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The optional parameter `lang` has been added in order to be compliant with the SOAP 1.2 specification. |

# Examples

<div class="example">

<div class="title">

Some examples

</div>

```
<?php
function test($x)
{
    return new SoapFault("Server", "Some error message");
}

$server = new SoapServer(null, array('uri' => "http://test-uri/"));
$server->addFunction("test");
$server->handle();
?>

    
```

</div>

It is possible to use PHP exception mechanism to throw SOAP Fault.

<div class="example">

<div class="title">

Some examples

</div>

```
<?php
function test($x)
{
    throw new SoapFault("Server", "Some error message");
}

$server = new SoapServer(null, array('uri' => "http://test-uri/"));
$server->addFunction("test");
$server->handle();
?>

    
```

</div>

# See Also

SoapServer::fault, `is_soap_fault`
