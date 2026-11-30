<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-restore.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_restore

Restore previously save context

# Description

    bool ps_restore(resource $psdoc)

Restores a previously saved graphics context. Any call of `ps_save` must be accompanied by a call to `ps_restore`. All coordinate transformations, line style settings, color settings, etc. are being restored to the state before the call of `ps_save`.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_save`
