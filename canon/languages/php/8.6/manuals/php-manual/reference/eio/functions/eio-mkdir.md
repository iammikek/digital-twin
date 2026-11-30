<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-mkdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_mkdir

Create directory

# Description

    resource eio_mkdir(string $path, int $mode, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_mkdir` creates directory with specified access `mode`.

# Parameters

`path`  
Path for the new directory.

`mode`  
Access mode, e.g. 0755

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_mkdir` returns request resource on success,.

# Examples

<div class="example">

<div class="title">

`eio_mkdir` example

</div>

```
<?php
$temp_dirname = "eio-temp-dir";

/* Is called when eio_mkdir() finishes */
function my_mkdir_callback($data, $result) {
 if ($result == 0 && is_dir($temp_dirname)
   && !is_readable($temp_dirname)
   && is_writable($temp_dirname)) {
  echo "eio_mkdir_ok";
 }

 // Remove directory
    if (file_exists($data))
        rmdir($temp_dirname);
}

// Create directory with access mode 0300
eio_mkdir($temp_dirname, 0300, EIO_PRI_DEFAULT, "my_mkdir_callback", $temp_dirname);
eio_event_loop();
?>

   
```

    eio_mkdir_ok

       

</div>

# See Also

eio_rmdir
