<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-fchown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_fchown

Change file ownership

# Description

    resource eio_fchown(mixed $fd, int $uid, [int $gid = -1], [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_fchown` changes ownership of the file specified by `fd` file descriptor.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor.

`uid`  
User ID. Is ignored when equal to -1.

`gid`  
Group ID. Is ignored when equal to -1.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_fchown` returns request resource on success,.

# See Also

eio_fchmod
