<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-set-value.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_set_value

Sets certain values

# Description

    bool ps_set_value(resource $psdoc, string $name, float $value)

Sets several values which are used by many functions. Parameters are by definition float values.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`name`  
The `name` can be one of the following:

textrendering  
The way how text is shown.

textx  
The x coordinate for text output.

texty  
The y coordinate for text output.

wordspacing  
The distance between words relative to the width of a space.

leading  
The distance between lines in pixels.

`value`  
The value of the parameter.

# Return Values

# See Also

`ps_get_value`, `ps_set_parameter`
