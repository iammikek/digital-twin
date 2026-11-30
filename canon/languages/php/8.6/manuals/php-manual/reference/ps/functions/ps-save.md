<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-save.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_save

Save current context

# Description

    bool ps_save(resource $psdoc)

Saves the current graphics context, containing colors, translation and rotation settings and some more. A saved context can be restored with `ps_restore`.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_restore`
