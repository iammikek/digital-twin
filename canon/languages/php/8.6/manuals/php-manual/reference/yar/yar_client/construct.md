<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar_client/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yar_Client::\_\_construct

Create a client

# Description

<div data-wrapper="1" role="Yar_Client">

final

</div>

<div data-wrapper="1" role="Yar_Client">

public

</div>

<div data-wrapper="1" role="Yar_Client">

Yar_Client::\_\_construct

</div>

<div data-wrapper="1" role="Yar_Client">

string

</div>

<div data-wrapper="1" role="Yar_Client">

uri

</div>

<div data-wrapper="1" role="Yar_Client">

array

</div>

<div data-wrapper="1" role="Yar_Client">

null

</div>

<div data-wrapper="1" role="Yar_Client">

options

</div>

<div data-wrapper="1" role="Yar_Client">

null

</div>

Creates a `Yar_Client` for the RPC service located at `uri`.

# Parameters

`uri`  
Address of the RPC service. The protocol is derived from the scheme: `http://` and `https://` select the HTTP transport, `tcp://` selects the TCP transport, and `unix://` selects the Unix socket transport.

`options`  
An `array` of client options, keyed by the `YAR_OPT_*` constants, equivalent to calling Yar_Client::setOpt for each entry. Invalid options are silently skipped.

# Return Values

A new `Yar_Client` instance.

# Errors/Exceptions

If the URI does not start with a supported scheme, a Yar_Client_Protocol_Exception is thrown.

# Examples

<div class="example">

<div class="title">

Yar_Client::\_\_construct example

</div>

```
<?php
$client = new Yar_Client("http://api.example.com/operator.php");

/* with options */
$client = new Yar_Client("http://api.example.com/operator.php", [
    YAR_OPT_TIMEOUT => 1000,
    YAR_OPT_PACKAGER => "json",
]);
?>

   
```

</div>

# See Also

Yar_Client::call

Yar_Client::setOpt
