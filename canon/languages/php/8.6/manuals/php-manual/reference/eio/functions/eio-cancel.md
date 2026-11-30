<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-cancel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_cancel

Cancels a request

# Description

    void eio_cancel(resource $req)

`eio_cancel` cancels a request specified by `req`

# Parameters

`req`  
The request resource

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

# Examples

<div class="example">

<div class="title">

`eio_cancel` example

</div>

```
<?php
 /* Is called when eio_nop() finished */
 function my_nop_cb($data, $result) {
  echo "my_nop ", $data, "\n";
 }

// This eio_nop() call will be cancelled
$req = eio_nop(EIO_PRI_DEFAULT, "my_nop_cb", "1");
var_dump($req);
eio_cancel($req);

// This time eio_nop() will be processed
eio_nop(EIO_PRI_DEFAULT, "my_nop_cb", "2");

// Process requests
eio_event_loop();
?>

   
```

    resource(4) of type (EIO Request Descriptor)
    my_nop 2

       

</div>

# See Also

eio_grp_cancel
