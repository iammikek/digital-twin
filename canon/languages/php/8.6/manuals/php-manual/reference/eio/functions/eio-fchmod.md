<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-fchmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_fchmod

Change file permissions

# Description

    resource eio_fchmod(mixed $fd, int $mode, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_fchmod` changes permissions for the file specified by `fd` file descriptor.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor, e.g. returned by `eio_open`.

`mode`  
The new permissions. E.g. 0644.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_fchmod` returns request resource on success,.

# See Also

eio_fchown
