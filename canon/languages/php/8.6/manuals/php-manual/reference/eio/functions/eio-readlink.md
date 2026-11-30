<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-readlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_readlink

Read value of a symbolic link

# Description

    resource eio_readlink(string $path, int $pri, callable $callback, [mixed $data = NULL])

# Parameters

`path`  
Source symbolic link path

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_readlink` returns request resource on success,.

# Examples

<div class="example">

<div class="title">

`eio_readlink` example

</div>

```
<?php
$filename = dirname(__FILE__)."/symlink.dat";
touch($filename);
$link = dirname(__FILE__)."/symlink.link";
$hardlink = dirname(__FILE__)."/hardlink.link";

function my_hardlink_cb($data, $result) {
    global $link, $filename;
    var_dump(file_exists($data) && !is_link($data));
    @unlink($data);

    eio_symlink($filename, $link, EIO_PRI_DEFAULT, "my_symlink_cb", $link);
}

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

eio_link($filename, $hardlink, EIO_PRI_DEFAULT, "my_hardlink_cb", $hardlink);
eio_event_loop();
?>

   
```

    bool(true)
    bool(true)
    string(16) "/tmp/symlink.dat"

       

</div>

# See Also

eio_symlink
