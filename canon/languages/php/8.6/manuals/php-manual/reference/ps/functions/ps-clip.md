<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-clip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_clip

Clips drawing to current path

# Description

    bool ps_clip(resource $psdoc)

Takes the current path and uses it to define the border of a clipping area. Everything drawn outside of that area will not be visible.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_closepath`
