<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SoapClient class provides a client for [SOAP 1.1](https://www.w3.org/TR/soap11/), [SOAP 1.2](https://www.w3.org/TR/soap12/) servers. It can be used in WSDL or non-WSDL mode.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SoapClient

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

uri

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

style

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

use

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

location

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

trace

</div>

<div data-wrapper="1" role="class">

false

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

compression

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

Soap\Sdl

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

sdl

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

typemap

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

resource

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

httpsocket

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

Soap\Url

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

httpurl

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_login

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_password

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

\_use_digest

</div>

<div data-wrapper="1" role="class">

false

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_digest

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_proxy_host

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_proxy_port

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_proxy_login

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_proxy_password

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

\_exceptions

</div>

<div data-wrapper="1" role="class">

true

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_encoding

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_classmap

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_features

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

\_connection_timeout

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

resource

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_stream_context

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_user_agent

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

\_keep_alive

</div>

<div data-wrapper="1" role="class">

true

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_ssl_method

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

\_soap_version

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_use_proxy

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

\_cookies

</div>

<div data-wrapper="1" role="class">

\[\]

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_\_default_headers

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

SoapFault

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_\_soap_fault

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_\_last_request

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_\_last_response

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_\_last_request_headers

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_\_last_response_headers

</div>

<div data-wrapper="1" role="class">

null

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`__default_headers`  

`__last_request`  

`__last_request_headers`  

`__last_response`  

`__last_response_headers`  

`__soap_fault`  

`_classmap`  

`_connection_timeout`  

`_cookies`  

`_digest`  

`_encoding`  

`_exceptions`  

`_features`  

`_keep_alive`  

`_login`  

`_password`  

`_proxy_host`  

`_proxy_login`  

`_proxy_password`  

`_proxy_port`  

`_soap_version`  

`_ssl_method`  

`_stream_context`  

`_use_digest`  

`_use_proxy`  

`_user_agent`  

`compression`  

`httpsocket`  

`httpurl`  

`location`  

`sdl`  

`style`  

`trace`  

`typemap`  
An array of type mappings used for custom XML-to-PHP type conversions, or `null` if no type mappings are configured. As of PHP 8.4.0, this property is of type `array`; previously it was of type `resource`. Code using `is_resource` to check this property must be updated accordingly.

`uri`  

`use`  

</div>
