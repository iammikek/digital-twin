<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-fallocate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_fallocate

Allows the caller to directly manipulate the allocated disk space for a file

# Description

    resource eio_fallocate(mixed $fd, int $mode, int $offset, int $length, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_fallocate` allows the caller to directly manipulate the allocated disk space for the file specified by `fd` file descriptor for the byte range starting at `offset` and continuing for `length` bytes.

> [!NOTE]
> `EIO_O_CREAT` should be logically *OR*'d with `EIO_O_WRONLY`, or `EIO_O_RDWR`

# Parameters

`fd`  
Stream, Socket resource, or numeric file descriptor, e.g. returned by `eio_open`.

`mode`  
Currently only one flag is supported for mode: `EIO_FALLOC_FL_KEEP_SIZE` (the same as POSIX constant `FALLOC_FL_KEEP_SIZE`).

`offset`  
Specifies start of the byte range.

`length`  
Specifies length of the byte range.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_fallocate` returns request resource on success,.
