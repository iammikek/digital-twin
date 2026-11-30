<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar_client/call.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yar_Client::call

Call a remote service

# Description

    mixed Yar_Client::call(string $method, array $arguments)

Issues an RPC call to the remote method `method`. This is exactly what happens when a non-existent method is invoked on a `Yar_Client` object (via PHP's `__call` magic method); Yar_Client::call only exists so that remote methods literally named `call` or `__call` can still be reached.

# Parameters

`method`  
The name of the remote service method.

`arguments`  
The list of arguments passed to the remote method.

# Return Values

Returns the return value of the remote service method.

# Errors/Exceptions

When the remote method does not exist on the server, or is not public, the client throws a Yar_Client_Exception with the code `YAR_ERR_REQUEST`. See [Yar_Client_Exception](#class.yar-client-exception) for the other client-side failures and their exception classes.

# Examples

<div class="example">

<div class="title">

Yar_Client::call example

</div>

```
<?php
$client = new Yar_Client("http://api.example.com/operator.php");

/* The usual way: invoke the remote method as if it were local.
 * This is translated into call("add", array(1, 2)) behind the scenes. */
var_dump($client->add(1, 2));

/* Equivalent: call the method explicitly by name */
var_dump($client->call("add", array(1, 2)));

/* Needed only when the remote service literally exposes a method
 * named call (or __call), which the magic __call cannot reach */
var_dump($client->call("call", array($some_argument)));
?>

   
```

    int(3)
    int(3)
    ...

       

</div>

# See Also

Yar_Client::setOpt
