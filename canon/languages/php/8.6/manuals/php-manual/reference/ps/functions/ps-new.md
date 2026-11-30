<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-new.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_new

Creates a new PostScript document object

# Description

    resource ps_new()

Creates a new document instance. It does not create the file on disk or in memory, it just sets up everything. `ps_new` is usually followed by a call of `ps_open_file` to actually create the postscript document.

# Parameters

# Return Values

Resource of PostScript document. The return value is passed to all other functions as the first argument.

# See Also

`ps_delete`
