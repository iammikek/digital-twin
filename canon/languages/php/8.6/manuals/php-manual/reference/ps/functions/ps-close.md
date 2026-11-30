<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_close

Closes a PostScript document

# Description

    bool ps_close(resource $psdoc)

Closes the PostScript document.

This function writes the trailer of the PostScript document. It also writes the bookmark tree. `ps_close` does not free any resources, which is done by `ps_delete`.

This function is also called by `ps_delete` if it has not been called before.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_open_file`, `ps_delete`
