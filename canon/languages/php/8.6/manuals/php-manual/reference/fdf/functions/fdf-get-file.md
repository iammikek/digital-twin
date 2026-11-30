<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-get-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_get_file

Get the value of the /F key

# Description

    string fdf_get_file(resource $fdf_document)

Gets the value of the `/F` key.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

# Return Values

Returns the key value, as a string.

# See Also

fdf_set_file
