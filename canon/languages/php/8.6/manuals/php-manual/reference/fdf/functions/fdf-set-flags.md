<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-set-flags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_set_flags

Sets a flag of a field

# Description

    bool fdf_set_flags(resource $fdf_document, string $fieldname, int $whichFlags, int $newFlags)

Sets certain flags of the given field.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`fieldname`  
Name of the FDF field, as a string.

`whichFlags`  

`newFlags`  

# Return Values

# See Also

fdf_set_opt
