<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-utime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_utime

Change file last access and modification times

# Description

    resource eio_utime(string $path, float $atime, float $mtime, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

# Parameters

`path`  
Path to the file.

`atime`  
Access time

`mtime`  
Modification time

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_utime` returns request resource on success,.

# See Also

eio_futime
