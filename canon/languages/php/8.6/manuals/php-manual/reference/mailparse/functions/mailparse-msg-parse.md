<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/functions/mailparse-msg-parse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mailparse_msg_parse

Incrementally parse data into buffer

# Description

    bool mailparse_msg_parse(resource $mimemail, string $data)

Incrementally parse data into the supplied mime mail resource.

This function allow you to stream portions of a file at a time, rather than read and parse the whole thing.

# Parameters

`mimemail`  
A valid `MIME` resource.

`data`  
> [!NOTE]
> The final chunk of `data` is supposed to end with a newline (`CRLF`); otherwise the last line of the message will not be parsed.

# Return Values
