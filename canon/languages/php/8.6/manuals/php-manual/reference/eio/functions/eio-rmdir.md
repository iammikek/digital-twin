<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-rmdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_rmdir

Remove a directory

# Description

    resource eio_rmdir(string $path, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_rmdir` removes a directory.

# Parameters

`path`  
Directory path

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_rmdir` returns request resource on success,.

# Examples

<div class="example">

<div class="title">

`eio_rmdir` example

</div>

```
<?php
$temp_dirname = "eio-temp-dir";
mkdir($temp_dirname);

function my_rmdir_callback($data, $result) {
    if ($result == 0 && !file_exists($data)) {
        echo "eio_rmdir_ok";
    } else if (file_exists($data)) {
        rmdir($data);
    }
}


eio_rmdir($temp_dirname, EIO_PRI_DEFAULT, "my_rmdir_callback", $temp_dirname);
eio_event_loop();
?>

   
```

    eio_rmdir_ok

       

</div>

# See Also

eio_mkdir
