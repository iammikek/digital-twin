<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-get-buffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_get_buffer

Fetches the full buffer containig the generated PS data

# Description

    string ps_get_buffer(resource $psdoc)

This function is not implemented yet. It will always return an empty string. The idea for a later implementation is to write the contents of the postscript file into an internal buffer if in memory creation is requested, and retrieve the buffer content with this function. Currently, documents created in memory are send to the browser without buffering.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# See Also

`ps_open_file`
