<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-set-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_set_status

Set the value of the /STATUS key

# Description

    bool fdf_set_status(resource $fdf_document, string $status)

Sets the value of the `/STATUS` key. When a client receives a FDF with a status set it will present the value in an alert box.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`status`  

# Return Values

# See Also

fdf_get_status
