<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-event-loop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_event_loop

Polls libeio until all requests proceeded

# Description

    bool eio_event_loop()

`eio_event_loop` polls libeio until all requests proceeded.

# Parameters

# Return Values

`eio_event_loop` returns `true` on success,.

# Examples

<div class="example">

<div class="title">

`eio_event_loop` example

</div>

```
 
<?php
$temp_filename = "eio-temp-file.tmp";
touch($temp_filename);

/* Is called when eio_chmod() finished */
function my_chmod_callback($data, $result) {
    global $temp_filename;

    if ($result == 0 && !is_readable($temp_filename) && is_writable($temp_filename)) {
        echo "eio_chmod_ok";
    }

    @unlink($temp_filename);
}

eio_chmod($temp_filename, 0200, EIO_PRI_DEFAULT, "my_chmod_callback");
eio_event_loop();
?>
```

     
    eio_chmod_ok
     
     

</div>

# See Also

eio_poll
