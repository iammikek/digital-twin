<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-request-abstract.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Request_Abstract` is the base class of the request objects. It encapsulates the request environment: the module, controller and action resolved by routing, the request parameters, and accessors for the superglobals (query string, POST, cookie, server, environment and uploaded files).

</div>

<div data-wrapper="1" role="class">

Two concrete implementations are provided: `Yaf_Request_Http`, initialized from an actual web request, and `Yaf_Request_Simple`, a synthetic request used in tests and CLI scripts.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Request_Abstract

</div>

<div data-wrapper="1" role="class">

Yaf_Request_Abstract

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Yaf_Request_Abstract::SCHEME_HTTP

</div>

<div data-wrapper="1" role="class">

http

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

Yaf_Request_Abstract::SCHEME_HTTPS

</div>

<div data-wrapper="1" role="class">

https

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

module

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

controller

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

action

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

method

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

params

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

language

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_exception

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_base_uri

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

uri

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

dispatched

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

routed

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`module`  

`controller`  

`action`  

`method`  

`params`  

`language`  

`_exception`  

`_base_uri`  

`uri`  

`dispatched`  

`routed`  

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Yaf_Request_Abstract::SCHEME_HTTP`  

`Yaf_Request_Abstract::SCHEME_HTTPS`  

</div>
