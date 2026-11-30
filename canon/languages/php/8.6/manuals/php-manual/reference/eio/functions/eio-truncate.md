<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-truncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_truncate

Truncate a file

# Description

    resource eio_truncate(string $path, [int $offset = 0], [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_truncate` causes the regular file named by `path` to be truncated to a size of precisely `length` bytes

# Parameters

`path`  
File path

`offset`  
Offset from beginning of the file.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_truncate` returns request resource on success,.

# See Also

eio_ftruncate
