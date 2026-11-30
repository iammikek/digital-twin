<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-set-parameter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_set_parameter

Sets certain parameters

# Description

    bool ps_set_parameter(resource $psdoc, string $name, string $value)

Sets several parameters which are used by many functions. Parameters are by definition string values.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`name`  
For a list of possible names see `ps_get_parameter`.

`value`  
The value of the parameter.

# Return Values

# See Also

`ps_get_parameters`, `ps_set_value`
