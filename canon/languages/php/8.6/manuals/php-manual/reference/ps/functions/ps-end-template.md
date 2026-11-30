<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-end-template.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_end_template

End a template

# Description

    bool ps_end_template(resource $psdoc)

Ends a template which was started with `ps_begin_template`. Once a template has been ended, it can be used like an image.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_begin_template`
