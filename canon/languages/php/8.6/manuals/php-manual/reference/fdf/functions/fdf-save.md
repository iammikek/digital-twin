<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-save.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_save

Save a FDF document

# Description

    bool fdf_save(resource $fdf_document, [string $filename])

Saves a FDF document.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`filename`  
If provided, the resulting FDF will be written in this parameter. Otherwise, this function will write the FDF to the default PHP output stream.

# Return Values

# See Also

fdf_close

fdf_create

fdf_save_string
