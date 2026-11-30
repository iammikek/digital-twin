<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-sendfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_sendfile

Transfer data between file descriptors

# Description

    resource eio_sendfile(mixed $out_fd, mixed $in_fd, int $offset, int $length, [int $pri], [callable $callback], [string $data])

`eio_sendfile` copies data between one file descriptor and another. See `SENDFILE(2)` man page for details.

# Parameters

`out_fd`  
Output stream, Socket resource, or file descriptor. Should be opened for writing.

`in_fd`  
Input stream, Socket resource, or file descriptor. Should be opened for reading.

`offset`  
Offset within the source file.

`length`  
Number of bytes to copy.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_sendfile` returns request resource on success,.
