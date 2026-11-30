<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ctype/getfuncparametercount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI\CType::getFuncParameterCount

Retrieve the count of parameters of a function type

# Description

    int FFI\CType::getFuncParameterCount()

# Parameters

# Return Values

Returns the number of parameters for the underlying function type. If the underlying type is not a function, an FFI\Exception is thrown.
