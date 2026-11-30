<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar-client.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The client side of the Yar RPC framework. A client is bound to a single service address; invoking any undefined method on it issues a remote call with that method name and the given arguments.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yar_Client

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

\_protocol

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

\_uri

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

\_options

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

\_running

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_protocol`  
Read-only. The protocol derived from the service address: one of `YAR_CLIENT_PROTOCOL_HTTP`, `YAR_CLIENT_PROTOCOL_TCP` or `YAR_CLIENT_PROTOCOL_UNIX`.

`_uri`  
Read-only. The service address the client was created with.

`_options`  
Read-only. An `array` of the options set on this client, keyed by the `YAR_OPT_*` constants, or `null` if none were set.

`_running`  
Read-only. Whether a call issued by this client is currently in progress.

</div>
