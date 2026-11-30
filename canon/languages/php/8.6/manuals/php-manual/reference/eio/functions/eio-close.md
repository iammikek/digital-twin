<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_close

Close file

# Description

    resource eio_close(mixed $fd, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_close` closes file specified by `fd`.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_close` returns request resource on success,.

# See Also

eio_open
