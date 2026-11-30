<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-blob-echo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_blob_echo

Output blob contents to browser

# Description

    bool ibase_blob_echo(string $blob_id)

    bool ibase_blob_echo(resource $link_identifier, string $blob_id)

This function opens a BLOB for reading and sends its contents directly to standard output (the browser, in most cases).

# Parameters

`link_identifier`  
An InterBase link identifier. If omitted, the last opened link is assumed.

`blob_id`  

# Return Values

# See Also

ibase_blob_open

ibase_blob_close

ibase_blob_get
