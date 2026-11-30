<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-unlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_unlink

Delete a name and possibly the file it refers to

# Description

    resource eio_unlink(string $path, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_unlink` deletes a name from the file system.

# Parameters

`path`  
Path to file

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_unlink` returns request resource on success,.
