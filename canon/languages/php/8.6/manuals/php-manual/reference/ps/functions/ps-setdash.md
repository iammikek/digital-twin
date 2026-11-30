<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-setdash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_setdash

Sets appearance of a dashed line

# Description

    bool ps_setdash(resource $psdoc, float $on, float $off)

Sets the length of the black and white portions of a dashed line.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`on`  
The length of the dash.

`off`  
The length of the gap between dashes.

# Return Values

# See Also

`ps_setpolydash`
