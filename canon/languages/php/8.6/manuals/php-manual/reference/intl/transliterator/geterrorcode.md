<!-- Source: PHP Documentation, php/doc-en, reference/intl/transliterator/geterrorcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Transliterator::getErrorCode

transliterator_get_error_code

Get last error code

# Description

    int Transliterator::getErrorCode()

    int transliterator_get_error_code(Transliterator $transliterator)

Gets the last error code for this transliterator.

# Parameters

`transliterator`  

# Return Values

The error code on success, or `false` if none exists, or on failure.

# See Also

Transliterator::getErrorMessage, Transliterator::listIDs
