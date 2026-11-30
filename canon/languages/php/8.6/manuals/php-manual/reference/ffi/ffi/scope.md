<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/scope.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::scope

Instantiates an FFI object with C declarations parsed during preloading

# Description

    FFI FFI::scope(string $name)

Instantiates an FFI object with C declarations parsed during preloading.

The FFI::scope method is safe to call multiple times for the same scope. Multiple references to the same scope may be loaded at the same time.

# Parameters

`name`  
The scope name defined by a special `FFI_SCOPE` define.

# Return Values

Returns the freshly created `FFI` object.

# See Also

FFI::load
