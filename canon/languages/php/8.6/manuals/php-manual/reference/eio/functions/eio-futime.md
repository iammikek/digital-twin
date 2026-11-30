<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-futime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_futime

Change file last access and modification times

# Description

    resource eio_futime(mixed $fd, float $atime, float $mtime, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_futime` changes file last access and modification times.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor, e.g. returned by `eio_open`

`atime`  
Access time

`mtime`  
Modification time

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_futime` returns request resource on success,.

# See Also

eio_utime
