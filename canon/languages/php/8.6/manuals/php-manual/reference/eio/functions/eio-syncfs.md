<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-syncfs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_syncfs

Calls Linux' syncfs syscall, if available

# Description

    resource eio_syncfs(mixed $fd, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

# Parameters

`fd`  
File descriptor

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_syncfs` returns request resource on success,.
