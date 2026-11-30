<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/functions/mailparse-msg-parse-file.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mailparse_msg_parse_file

Parses a file

# Description

    resource mailparse_msg_parse_file(string $filename)

Parses a file. This is the optimal way of parsing a mail file that you have on disk.

# Parameters

`filename`  
Path to the file holding the message. The file is opened and streamed through the parser.

> [!NOTE]
> The message contained in `filename` is supposed to end with a newline (`CRLF`); otherwise the last line of the message will not be parsed.

# Return Values

Returns a `MIME` resource representing the structure, or `false` on error.

# Notes

> [!NOTE]
> It is recommended to call `mailparse_msg_free` on the result of this function, when it is no longer needed, to avoid memory leaks.

# See Also

mailparse_msg_free

mailparse_msg_create
