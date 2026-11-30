<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-ftruncate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_ftruncate

Truncate a file

# Description

    resource eio_ftruncate(mixed $fd, [int $offset = 0], [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_ftruncate` causes a regular file referenced by `fd` file descriptor to be truncated to precisely `length` bytes.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor.

`offset`  
Offset from beginning of the file

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_ftruncate` returns request resource on success,.

# See Also

eio_truncate
