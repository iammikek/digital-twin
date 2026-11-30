<!-- Source: PHP Documentation, php/doc-en, reference/fdf/functions/fdf-set-submit-form-action.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

fdf_set_submit_form_action

Sets a submit form action of a field

# Description

    bool fdf_set_submit_form_action(resource $fdf_document, string $fieldname, int $trigger, string $script, int $flags)

Sets a submit form action for the given field.

# Parameters

`fdf_document`  
The FDF document handle, returned by `fdf_create`, `fdf_open` or `fdf_open_string`.

`fieldname`  
Name of the FDF field, as a string.

`trigger`  

`script`  

`flags`  

# Return Values

# See Also

fdf_set_javascript_action
