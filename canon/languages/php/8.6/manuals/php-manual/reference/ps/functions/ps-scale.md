<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-scale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_scale

Sets scaling factor

# Description

    bool ps_scale(resource $psdoc, float $x, float $y)

Sets horizontal and vertical scaling of the coordinate system.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`x`  
Scaling factor in horizontal direction.

`y`  
Scaling factor in vertical direction.

# Return Values

# See Also

`ps_rotate`, `ps_translate`
