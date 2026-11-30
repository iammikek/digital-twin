<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-chown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_chown

Change file/directory ownership

# Description

    resource eio_chown(string $path, int $uid, [int $gid = -1], [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_chown` changes ownership of a file, or directory. The new owner is specified by `uid`, and the group by `gid`.

# Parameters

`path`  
Path to file or directory.

`uid`  
User ID. Is ignored when equal to -1.

`gid`  
Group ID. Is ignored when equal to -1.

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_chown` returns request resource on success,.

# See Also

eio_chmod
