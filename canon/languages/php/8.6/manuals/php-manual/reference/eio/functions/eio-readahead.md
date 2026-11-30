<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-readahead.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_readahead

Perform file readahead into page cache

# Description

    resource eio_readahead(mixed $fd, int $offset, int $length, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_readahead` populates the page cache with data from a file so that subsequent reads from that file will not block on disk I/O. See `READAHEAD(2)` man page for details.

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor

`offset`  
Starting point from which data is to be read.

`length`  
Number of bytes to be read.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_readahead` returns request resource on success,.
