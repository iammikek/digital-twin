<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-nreqs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_nreqs

Returns number of requests to be processed

# Description

    int eio_nreqs()

`eio_nreqs` could be called in a custom loop calling `eio_poll`.

# Parameters

# Return Values

`eio_nreqs` returns number of requests to be processed.

# Examples

<div class="example">

<div class="title">

`eio_nreqs` example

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

eio_poll

eio_nready
