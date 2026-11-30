<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar-server-exception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="exception">

Thrown on the client side when the RPC request failed on the server. If the remote service method itself threw an exception, its message, code, file, line and class name are carried over, and Yar_Server_Exception::getType returns the class name of the original exception.

</div>

# Class synopsis

<div data-wrapper="1" role="exception">

Yar_Server_Exception

</div>

<div data-wrapper="1" role="exception">

extends

</div>

<div data-wrapper="1" role="exception">

Exception

</div>

<div role="exception" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="exception">

protected

</div>

<div data-wrapper="1" role="exception">

string

</div>

<div data-wrapper="1" role="exception">

\_type

</div>

<div data-wrapper="1" role="exception">

"Yar_Exception_Server"

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="exception" data-wrapper="1" role="comment">

Methods

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="exception">

`_type`  
The class name of the exception thrown by the remote service, or `"Yar_Exception_Server"` if the error was not caused by a userland exception. Read via Yar_Server_Exception::getType.

</div>
