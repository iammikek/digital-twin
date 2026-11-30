<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-stroke.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_stroke

Draws the current path

# Description

    bool ps_stroke(resource $psdoc)

Draws the path constructed with previously called drawing functions like `ps_lineto`.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_closepath_stroke`, `ps_fill`, `ps_fill_stroke`
