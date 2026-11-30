<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-get-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_get_status

Get the value of the /STATUS key

# Description

    string fdf_get_status(resource $fdf_document)

Gets the value of the `/STATUS` key.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

# Return Values

Returns the key value, as a string.

# See Also

fdf_set_status
