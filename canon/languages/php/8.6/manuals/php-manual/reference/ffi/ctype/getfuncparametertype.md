<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ctype/getfuncparametertype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI\CType::getFuncParameterType

Retrieve the type of a function parameter

# Description

    FFI\CType FFI\CType::getFuncParameterType(int $index)

Returns the type of a parameter for the underlying function type.

# Parameters

`index`  
Index of the function parameter, zero-based.

# Return Values

Returns the type of a parameter for the underlying function type. If the underlying type is not a function, or the given index is outside of the range of parameters of the function, an FFI\Exception is thrown.
