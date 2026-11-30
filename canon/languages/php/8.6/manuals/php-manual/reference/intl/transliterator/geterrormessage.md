<!-- Source: PHP Documentation, php/doc-en, reference/intl/transliterator/geterrormessage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Transliterator::getErrorMessage

transliterator_get_error_message

Get last error message

# Description

    string Transliterator::getErrorMessage()

    string transliterator_get_error_message(Transliterator $transliterator)

Gets the last error message for this transliterator.

# Parameters

`transliterator`  

# Return Values

The error message on success, or `false` if none exists, or on failure.

# See Also

Transliterator::getErrorCode, Transliterator::listIDs
