<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapserver/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapServer::\_\_construct

SoapServer constructor

# Description

<div data-wrapper="1" role="SoapServer">

public

</div>

<div data-wrapper="1" role="SoapServer">

SoapServer::\_\_construct

</div>

<div data-wrapper="1" role="SoapServer">

string

</div>

<div data-wrapper="1" role="SoapServer">

null

</div>

<div data-wrapper="1" role="SoapServer">

wsdl

</div>

<div data-wrapper="1" role="SoapServer">

array

</div>

<div data-wrapper="1" role="SoapServer">

options

</div>

<div data-wrapper="1" role="SoapServer">

\[\]

</div>

This constructor allows the creation of `SoapServer` objects in WSDL or non-WSDL mode.

# Parameters

`wsdl`  
To use the SoapServer in WSDL mode, pass the URI of a WSDL file. Otherwise, pass `null` and set the `uri` option to the target namespace for the server.

`options`  
Allow setting a default SOAP version (`soap_version`), internal character encoding (`encoding`), and actor URI (`actor`).

The `classmap` option can be used to map some WSDL types to PHP classes. This option must be an array with WSDL types as keys and names of PHP classes as values. As of PHP 8.4.0, keys may also be specified using Clark notation, in the form `{namespace}type`, to map a type from a specific XML namespace, for example `'{http://example.com}foo'`.

The `typemap` option is an array of type mappings. Type mapping is an array with keys `type_name`, `type_ns` (namespace URI), `from_xml` (callback accepting one string parameter) and `to_xml` (callback accepting one object parameter).

The string returned by `to_xml` must be a well-formed XML element, which is copied into the SOAP message with its attributes and children. It must not start with a document type declaration or a processing instruction. If the callback returns anything else, such as plain text, a string that cannot be parsed as XML, or a non-string value, an empty element is sent, and no error or warning is raised.

The `cache_wsdl` option is one of `WSDL_CACHE_NONE`, `WSDL_CACHE_DISK`, `WSDL_CACHE_MEMORY` or `WSDL_CACHE_BOTH`.

There is also a `features` option which can be set to `SOAP_WAIT_ONE_WAY_CALLS`, `SOAP_SINGLE_ELEMENT_ARRAYS`, `SOAP_USE_XSI_ARRAY_TYPE`.

The `send_errors` option can be set to `false` to sent a generic error message ("Internal error") instead of the specific error message sent otherwise.

# Examples

<div class="example">

<div class="title">

`SoapServer::__construct` example

</div>

```
<?php

$server = new SoapServer("some.wsdl");

$server = new SoapServer("some.wsdl", array('soap_version' => SOAP_1_2));

$server = new SoapServer("some.wsdl", array('actor' => "http://example.org/ts-tests/C"));

$server = new SoapServer("some.wsdl", array('encoding'=>'ISO-8859-1'));

$server = new SoapServer(null, array('uri' => "http://test-uri/"));

class MyBook {
    public $title;
    public $author;
}

$server = new SoapServer("books.wsdl", array('classmap' => array('book' => "MyBook")));

?>

    
```

</div>

# See Also

SoapClient::\_\_construct
