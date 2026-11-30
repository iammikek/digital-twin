<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar_concurrent_client/reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yar_Concurrent_Client::reset

Clean all registered calls

# Description

    bool Yar_Concurrent_Client::reset()

Discards all calls registered with Yar_Concurrent_Client::call that have not been sent yet.

> [!NOTE]
> Yar_Concurrent_Client::loop empties the call list automatically once it has finished, so reset is only needed to abort a batch that was never sent.

# Parameters

# Return Values

Returns `true`, or `false` when the concurrent client is currently inside Yar_Concurrent_Client::loop, in which case an `E_WARNING`-level error is raised.

# Examples

<div class="example">

<div class="title">

`Yar_Concurrent_Client::reset` example

</div>

```
<?php
function callback($retval, $callinfo) {
    var_dump($retval);
}

Yar_Concurrent_Client::call("http://api.example.com/operator.php", "some_method", array("parameters"), "callback");

/* never sent: throw the registered call away */
Yar_Concurrent_Client::reset();
?>

   
```

</div>

# See Also

Yar_Concurrent_Client::call

Yar_Concurrent_Client::loop
