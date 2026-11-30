<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-response-abstract.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Response_Abstract` is the base class of the response object, which carries the headers and the content blocks to be sent to the client. It is instantiated by `Yaf_Dispatcher`; use Yaf_Dispatcher::getResponse to access it, typically inside controllers, actions or plugins.

</div>

<div data-wrapper="1" role="class">

The concrete subclasses are `Yaf_Response_Http` (used in web SAPIs, which actually sends HTTP headers) and `Yaf_Response_Cli` (used on the command line).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Response_Abstract

</div>

<div data-wrapper="1" role="class">

Yaf_Response_Abstract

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

Yaf_Response_Abstract::DEFAULT_BODY

</div>

<div data-wrapper="1" role="class">

"content"

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_header

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_body

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_sendheader

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_header`  
The HTTP headers set so far, as an array of header name/value pairs. Only meaningful for `Yaf_Response_Http`.

`_body`  
The content blocks, keyed by the content key (by default `content`, i.e. `Yaf_Response_Abstract::DEFAULT_BODY`).

`_sendheader`  
Whether headers should be sent together with the content. In `Yaf_Response_Http` it also tracks whether the headers have been sent already.

</div>
