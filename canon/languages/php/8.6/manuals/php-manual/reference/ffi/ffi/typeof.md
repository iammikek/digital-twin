<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/typeof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::typeof

Gets the FFI\CType of FFI\CData

# Description

    FFI\CType FFI::typeof(FFI\CData $ptr)

Gets the `FFI\CType` object representing the type of the given `FFI\CData` object.

# Parameters

`ptr`  
The handle of the pointer to a C data structure.

# Return Values

Returns the `FFI\CType` object representing the type of the given `FFI\CData` object.
