<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-write.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_write

Write to file

# Description

    resource eio_write(mixed $fd, string $str, [int $length = 0], [int $offset = 0], [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_write` writes up to `length` bytes from `str` at `offset` offset from the beginning of the file.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor, e.g. returned by `eio_open`

`str`  
Source string

`length`  
Maximum number of bytes to write.

`offset`  
Offset from the beginning of file.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_write` returns request resource on success,.

# See Also

eio_open
