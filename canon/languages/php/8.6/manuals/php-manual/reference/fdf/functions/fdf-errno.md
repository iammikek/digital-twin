<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-errno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_errno

Return error code for last fdf operation

# Description

    int fdf_errno()

Gets the error code set by the last FDF function call.

A textual description of the error may be obtained using `fdf_error`.

# Parameters

# Return Values

Returns the error code as an integer, or zero if there was no errors.

# See Also

fdf_error
