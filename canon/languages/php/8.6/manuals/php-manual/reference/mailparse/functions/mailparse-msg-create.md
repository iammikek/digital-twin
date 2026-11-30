<!-- Source: PHP Documentation, php/doc-en, reference/mailparse/functions/mailparse-msg-create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mailparse_msg_create

Create a mime mail resource

# Description

    resource mailparse_msg_create()

Create a `MIME` mail resource.

# Parameters

# Return Values

Returns a handle that can be used to parse a message.

# Notes

> [!NOTE]
> It is recommended to call `mailparse_msg_free` on the result of this function, when it is no longer needed, to avoid memory leaks.

# See Also

mailparse_msg_free

mailparse_msg_parse_file
