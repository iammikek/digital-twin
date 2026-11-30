<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-fdatasync.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_fdatasync

Synchronize a file's in-core state with storage device

# Description

    resource eio_fdatasync(mixed $fd, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_fdatasync` synchronizes a file's in-core state with storage device.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor, e.g. returned by `eio_open`.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_fdatasync` returns request resource on success,.
