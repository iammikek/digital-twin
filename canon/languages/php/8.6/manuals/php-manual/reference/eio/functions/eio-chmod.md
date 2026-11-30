<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-chmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_chmod

Change file/directory permissions

# Description

    resource eio_chmod(string $path, int $mode, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_chmod` changes file, or directory permissions. The new permissions are specified by `mode`.

# Parameters

`path`  
Path to the target file or directory

`mode`  
The new permissions. E.g. `0644`.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_chmod` returns request resource on success,.

# See Also

eio_chown
