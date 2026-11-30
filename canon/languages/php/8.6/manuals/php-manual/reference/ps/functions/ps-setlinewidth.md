<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-setlinewidth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_setlinewidth

Sets width of a line

# Description

    bool ps_setlinewidth(resource $psdoc, float $width)

Sets the line width for all following drawing operations.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`width`  
The width of lines in points.

# Return Values

# See Also

`ps_setlinecap`, `ps_setlinejoin`, `ps_setmiterlimit`
