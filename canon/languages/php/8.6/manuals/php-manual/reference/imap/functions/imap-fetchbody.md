<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-fetchbody.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_fetchbody

Fetch a particular section of the body of the message

# Description

    string imap_fetchbody(IMAP\Connection $imap, int $message_num, string $section, [int $flags = 0])

Fetch of a particular section of the body of the specified messages. Body parts are not decoded by this function.

# Parameters

`message_num`  
The message number

`section`  
The part number. It is a string of integers delimited by period which index into a body part list as per the IMAP4 specification

`flags`  
A bitmask with one or more of the following:

- `FT_UID` - The `message_num` is a UID

- `FT_PEEK` - Do not set the \Seen flag if not already set

- `FT_INTERNAL` - The return string is in internal format, will not canonicalize to CRLF.

# Return Values

Returns a particular section of the body of the specified messages as a text string, .

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_savebody`, `imap_fetchstructure`
