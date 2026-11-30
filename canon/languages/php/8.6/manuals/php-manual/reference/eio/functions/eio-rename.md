<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_rename

Change the name or location of a file

# Description

    resource eio_rename(string $path, string $new_path, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_rename` renames or moves a file to new location.

# Parameters

`path`  
Source path

`new_path`  
Target path

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_rename` returns request resource on success,.

# Examples

<div class="example">

<div class="title">

`eio_rename` example

</div>

```
<?php
$filename = dirname(__FILE__)."/eio-temp-file.dat";
touch($filename);
$new_filename = dirname(__FILE__)."/eio-temp-file-new.dat";

function my_rename_cb($data, $result) {
    global $filename, $new_filename;

    if ($result == 0 && !file_exists($filename) && file_exists($new_filename)) {
        @unlink($new_filename);
        echo "eio_rename_ok";
    } else {
        @unlink($filename);
    }
}

eio_rename($filename, $new_filename, EIO_PRI_DEFAULT, "my_rename_cb", $filename);
eio_event_loop();
?>

   
```

    eio_rename_ok

       

</div>
