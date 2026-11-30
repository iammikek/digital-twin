<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-fetchmime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_fetchmime

Fetch MIME headers for a particular section of the message

# Description

    string imap_fetchmime(IMAP\Connection $imap, int $message_num, string $section, [int $flags = 0])

Fetch the MIME headers of a particular section of the body of the specified messages.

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

Returns the MIME headers of a particular section of the body of the specified messages as a text string, .

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`imap_fetchbody`, `imap_fetchstructure`, `imap_fetchheader`
