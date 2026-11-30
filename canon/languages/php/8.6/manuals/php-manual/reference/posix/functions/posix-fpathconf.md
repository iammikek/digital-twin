<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-fpathconf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_fpathconf

Returns the value of a configurable limit

# Description

    int posix_fpathconf(resource $file_descriptor, int $name)

Returns the value of a configurable limit from `name` for `file_descriptor`.

# Parameters

`name`  
The name of the configurable limit, one of the following. `POSIX_PC_LINK_MAX`, `POSIX_PC_MAX_CANON`, `POSIX_PC_MAX_INPUT`, `POSIX_PC_NAME_MAX`, `POSIX_PC_PATH_MAX`, `POSIX_PC_PIPE_BUF`, `POSIX_PC_CHOWN_RESTRICTED`, `POSIX_PC_NO_TRUNC`, `POSIX_PC_ALLOC_SIZE_MIN`, `POSIX_PC_SYMLINK_MAX`.

# Return Values

Returns the configurable limit or `false`.

# Errors/Exceptions

Throws a `ValueError` when `resource` is invalid.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now sets `last_error` to `EBADF` and raises an `E_WARNING` when an invalid file descriptor is encountered. |

# Examples

<div id="function.posix-fpathconf.example.basic" class="example">

<div class="title">

`posix_fpathconf` example

</div>

This example will get the max path name's length in bytes for the current dir.

```
<?php
$fd = fopen(__DIR__, "r");
echo posix_fpathconf($fd, POSIX_PC_PATH_MAX);
?>

   
```

    4096

       

</div>

# See Also

posix_pathconf
