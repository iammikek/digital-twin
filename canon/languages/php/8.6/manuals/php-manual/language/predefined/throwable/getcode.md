<!-- Source: PHP Documentation, php/doc-en, language/predefined/throwable/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Throwable::getCode

Gets the exception code

# Description

    int Throwable::getCode()

Returns the error code associated with the thrown object.

# Parameters

# Return Values

Returns the exception code as `int` in `Exception` but possibly as other type in `Exception` descendants (for example as `string` in `PDOException`).

# See Also

Exception::getCode
