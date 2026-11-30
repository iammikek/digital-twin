<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-fstatvfs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_fstatvfs

Get file system statistics

# Description

    resource eio_fstatvfs(mixed $fd, int $pri, callable $callback, [mixed $data])

`eio_fstatvfs` returns file system statistics in `result` of `callback`.

# Parameters

`fd`  
A file descriptor of a file within the mounted file system.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_fstatvfs` returns request resource on success,.

# See Also

eio_statvfs
