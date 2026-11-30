<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-statvfs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_statvfs

Get file system statistics

# Description

    resource eio_statvfs(string $path, int $pri, callable $callback, [mixed $data])

`eio_statvfs` returns file system statistics information in `result` argument of `callback`

# Parameters

`path`  
Pathname of any file within the mounted file system

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_statvfs` returns request resource on success,. On success assigns `result` argument of `callback` to an array.

# Examples

<div class="example">

<div class="title">

`eio_statvfs` example

</div>

```
<?php
$tmp_filename = '/tmp/eio-file.tmp';
touch($tmp_filename);

function my_statvfs_callback($data, $result) {
    var_dump($data);
    var_dump($result);

 @unlink($data);
}

eio_statvfs($tmp_filename, EIO_PRI_DEFAULT, "my_statvfs_callback", $tmp_filename);
eio_event_loop();
?>

   
```

    string(17) "/tmp/eio-file.tmp"
    array(11) {
      ["f_bsize"]=>
      int(4096)
      ["f_frsize"]=>
      int(4096)
      ["f_blocks"]=>
      int(262144)
      ["f_bfree"]=>
      int(262111)
      ["f_bavail"]=>
      int(262111)
      ["f_files"]=>
      int(1540815)
      ["f_ffree"]=>
      int(1540743)
      ["f_favail"]=>
      int(1540743)
      ["f_fsid"]=>
      int(0)
      ["f_flag"]=>
      int(4102)
      ["f_namemax"]=>
      int(255)
    }

       

</div>
