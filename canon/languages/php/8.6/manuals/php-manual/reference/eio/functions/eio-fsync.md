<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-fsync.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_fsync

Synchronize a file's in-core state with storage device

# Description

    resource eio_fsync(mixed $fd, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

Synchronize a file's in-core state with storage device

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_fsync` returns request resource on success,.

# See Also

eio_sync
