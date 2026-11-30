<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-set-target-frame.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_set_target_frame

Set target frame for form display

# Description

    bool fdf_set_target_frame(resource $fdf_document, string $frame_name)

Sets the target frame to display a result PDF defined with `fdf_save_file` in.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`frame_name`  
The frame name, as a string.

# Return Values

# See Also

fdf_save_file
