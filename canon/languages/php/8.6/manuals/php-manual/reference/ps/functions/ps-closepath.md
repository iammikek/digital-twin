<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-closepath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_closepath

Closes path

# Description

    bool ps_closepath(resource $psdoc)

Connects the last point with the first point of a path. The resulting path can be used for stroking, filling, clipping, etc..

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_clip`, `ps_closepath_stroke`
