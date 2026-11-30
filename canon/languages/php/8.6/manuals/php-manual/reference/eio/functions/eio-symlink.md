<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-symlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_symlink

Create a symbolic link

# Description

    resource eio_symlink(string $path, string $new_path, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_symlink` creates a symbolic link `new_path` to `path`.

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

`eio_symlink` returns request resource on success,.

# Examples

<div class="example">

<div class="title">

`eio_symlink` example

</div>

```
<?php
$filename = dirname(__FILE__)."/symlink.dat";
touch($filename);
$link = dirname(__FILE__)."/symlink.link";

function my_symlink_cb($data, $result) {
    global $link, $filename;
    var_dump(file_exists($data) && is_link($data));

    if (!eio_readlink($data, EIO_PRI_DEFAULT, "my_readlink_cb", NULL)) {
        @unlink($link);
        @unlink($filename);
    }
}

function my_readlink_cb($data, $result) {
    global $filename, $link;
    var_dump($result);

    @unlink($link);
    @unlink($filename);
}

eio_symlink($filename, $link, EIO_PRI_DEFAULT, "my_symlink_cb", $link);
eio_event_loop();
?>

   
```

    bool(true)
    string(16) "/tmp/symlink.dat"

       

</div>

# See Also

eio_link
