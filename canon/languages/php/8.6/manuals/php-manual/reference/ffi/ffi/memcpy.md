<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/memcpy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::memcpy

Copies one memory area to another

# Description

    void FFI::memcpy(FFI\CData $to, FFI\CData $from, int $size)

Copies `size` bytes from the memory area `from` to the memory area `to`.

# Parameters

`to`  
The start of the memory area to copy to.

`from`  
The start of the memory area to copy from.

`size`  
The number of bytes to copy.

# Return Values
