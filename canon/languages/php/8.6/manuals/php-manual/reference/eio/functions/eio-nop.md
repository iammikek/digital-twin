<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-nop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_nop

Does nothing, except go through the whole request cycle

# Description

    resource eio_nop([int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_nop` does nothing, except go through the whole request cycle. Could be useful in debugging.

# Parameters

`pri`  

`callback`  

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_nop` returns request resource on success,.

# See Also

eio_busy
