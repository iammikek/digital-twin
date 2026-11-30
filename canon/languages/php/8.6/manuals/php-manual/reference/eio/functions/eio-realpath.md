<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-realpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_realpath

Get the canonicalized absolute pathname

# Description

    resource eio_realpath(string $path, int $pri, callable $callback, [string $data = NULL])

`eio_realpath` returns the canonicalized absolute pathname in `result` argument of `callback` function.

# Parameters

`path`  
Short pathname

`pri`  

`callback`  

`data`  

# Return Values

# Examples

<div class="example">

<div class="title">

`eio_realpath` example

</div>

```
<?php
var_dump(getcwd());

function my_realpath_callback($data, $result) {
    var_dump($result);
}

eio_realpath("../", EIO_PRI_DEFAULT, "my_realpath_callback");
eio_event_loop();
?>

   
```

    string(12) "/home/ruslan"
    string(5) "/home"

       

</div>
