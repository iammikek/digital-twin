<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar-server.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Wraps an object and exposes all of its public methods as a remote service, served over HTTP by Yar_Server::handle.

</div>

<div data-wrapper="1" role="class">

The PHP extension only provides an HTTP server. A TCP and Unix socket server speaking the same Yar protocol is provided by the [Yar C framework](https://github.com/laruence/yar-c).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yar_Server

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

object

</div>

<div data-wrapper="1" role="class">

\_executor

</div>

<div data-wrapper="1" role="class">

null

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_executor`  
The object whose public methods are exposed as RPC services.

</div>
