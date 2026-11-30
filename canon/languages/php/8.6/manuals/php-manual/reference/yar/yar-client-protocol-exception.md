<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar-client-protocol-exception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="exception">

Thrown when the response from the RPC service violates the Yar protocol, for example an unsupported protocol address or a malformed response header (exception code `YAR_ERR_PROTOCOL`).

</div>

<div data-wrapper="1" role="exception">

As of Yar 2.4.0 this also includes a response whose transaction id does not match the id of the request it answers. The client validates the `i` field of each response; a response carrying a different, non-zero transaction id (for example one misrouted by a proxy) is rejected. Responses with a zero or missing transaction id are still accepted for backward compatibility with older servers.

</div>

# Class synopsis

<div data-wrapper="1" role="exception">

Yar_Client_Protocol_Exception

</div>

<div data-wrapper="1" role="exception">

extends

</div>

<div data-wrapper="1" role="exception">

Yar_Client_Exception

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited methods

</div>
