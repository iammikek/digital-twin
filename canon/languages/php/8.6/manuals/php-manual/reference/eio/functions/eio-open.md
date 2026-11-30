<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_open

Opens a file

# Description

    resource eio_open(string $path, int $flags, int $mode, int $pri, callable $callback, [mixed $data = NULL])

`eio_open` opens file specified by `path` in access mode `mode` with the given `flags`.

# Parameters

`path`  
Path of the file to be opened.

> [!WARNING]
> In some SAPIs(e.g. *PHP-FPM*) it could fail, if you don't specify full path.

`flags`  
One of *EIO_O\_\** constants, or their combinations. *EIO_O\_\** constants have the same meaning, as their corresponding *O\_\** counterparts defined in `fnctl.h` C header file. Default is `EIO_O_RDWR`.

`mode`  
One of *EIO_S_I\** constants, or their combination (via bitwise OR operator). The constants have the same meaning as their *S_I\** counterparts defined in [sys/stat.h](https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/sys_stat.h.html) C header file. Required, if a file is created. Otherwise ignored.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_open` returns file descriptor in `result` argument of `callback` on success; otherwise, `result` is equal to `-1`.

# Examples

<div class="example">

<div class="title">

`eio_open` example

</div>

```
<?php
$temp_filename = "eio-temp-file.tmp";

/* Is called when eio_close() finishes */
function my_close_cb($data, $result) {
 // Zero indicates success
    var_dump($result == 0);
 @unlink($data);
}

/* Is called when eio_open() finishes */
function my_file_opened_callback($data, $result) {
 // $result should contain the file descriptor
    var_dump($result > 0);

    if ($result > 0) {
  // Close the file
        eio_close($result, EIO_PRI_DEFAULT, "my_close_cb", $data);
        eio_event_loop();
    }
}

// Create new file for reading and writing
// Deny group and others to do anything with that file
eio_open($temp_filename, EIO_O_CREAT | EIO_O_RDWR, EIO_S_IRUSR | EIO_S_IWUSR,
  EIO_PRI_DEFAULT, "my_file_opened_callback", $temp_filename);
eio_event_loop();
?>

   
```

    bool(true)
    bool(true)

       

</div>

# See Also

eio_mknod
