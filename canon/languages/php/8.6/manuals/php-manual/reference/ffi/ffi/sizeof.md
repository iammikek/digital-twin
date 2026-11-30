<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/sizeof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::sizeof

Gets the size of C data or types

# Description

    int FFI::sizeof(FFI\CData $ptr)

Returns the size of the given `FFI\CData` or `FFI\CType` object.

# Parameters

`ptr`  
The handle of the C data or type.

# Return Values

The size of the memory area pointed at by `ptr`.
