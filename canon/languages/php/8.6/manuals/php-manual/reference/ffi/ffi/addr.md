<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/addr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::addr

Creates an unmanaged pointer to C data

# Description

    FFI\CData FFI::addr(FFI\CData $ptr)

Creates an unmanaged pointer to the C data represented by the given `FFI\CData`. The source `ptr` must survive the resulting pointer. This function is mainly useful to pass arguments to C functions by pointer.

# Parameters

`ptr`  
The handle of the pointer to a C data structure.

# Return Values

Returns the freshly created `FFI\CData` object.
