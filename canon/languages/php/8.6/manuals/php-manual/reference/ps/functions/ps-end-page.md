<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-end-page.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_end_page

End a page

# Description

    bool ps_end_page(resource $psdoc)

Ends a page which was started with `ps_begin_page`. Ending a page will leave the current drawing context, which e.g. requires to reload fonts if they were loading within the page, and to set many other drawing parameters like the line width, or color.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_begin_page`
