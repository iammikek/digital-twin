<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-dup2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_dup2

Duplicate a file descriptor

# Description

    resource eio_dup2(mixed $fd, mixed $fd2, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_dup2` duplicates file descriptor.

# Parameters

`fd`  
Source stream, Socket resource, or numeric file descriptor

`fd2`  
Target stream, Socket resource, or numeric file descriptor

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_dup2` returns request resource on success,.
