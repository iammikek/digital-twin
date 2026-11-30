<!-- Source: PHP Documentation, php/doc-en, reference/eio/functions/eio-busy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

eio_busy

Artificially increase load. Could be useful in tests, benchmarking

# Description

    resource eio_busy(int $delay, [int $pri = EIO_PRI_DEFAULT], [callable $callback = NULL], [mixed $data = NULL])

`eio_busy` artificially increases load taking `delay` seconds to execute. May be used for debugging, or benchmarking.

# Parameters

`delay`  
Delay in seconds

`pri`  

`callback`  
This callback is called when all the group requests are done.

`data`  
Arbitrary variable passed to `callback`.

# Return Values

`eio_busy` returns request resource on success,.

# See Also

eio_nop
