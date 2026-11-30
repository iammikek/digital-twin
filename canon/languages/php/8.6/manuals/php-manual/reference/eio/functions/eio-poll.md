<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-poll.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_poll

Can be called whenever there are pending requests that need finishing

# Description

    int eio_poll()

`eio_poll` can be used to implement special event loop. For this `eio_nreqs` could be used to test if there are unprocessed requests.

> [!NOTE]
> Applicable only when implementing userspace event loop.

# Parameters

# Return Values

If any request invocation returns a non-zero value, returns that value. Otherwise, it returns `0`.

# Examples

<div class="example">

<div class="title">

`eio_poll` example

</div>

```
<?php
function res_cb($data, $result) {
    var_dump($data);
    var_dump($result);
}

eio_nop(EIO_PRI_DEFAULT, "res_cb", "1");
eio_nop(EIO_PRI_DEFAULT, "res_cb", "2");
eio_nop(EIO_PRI_DEFAULT, "res_cb", "3");

while (eio_nreqs()) {
    // Some specific IPC or so
    eio_poll();
}
?>

   
```

    string(1) "1"
    int(0)
    string(1) "3"
    int(0)
    string(1) "2"
    int(0)

       

</div>

# See Also

eio_nreqs
