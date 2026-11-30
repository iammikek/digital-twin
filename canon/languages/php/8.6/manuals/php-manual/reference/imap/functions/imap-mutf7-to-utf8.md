<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-mutf7-to-utf8.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_mutf7_to_utf8

Decode a modified UTF-7 string to UTF-8

# Description

    string imap_mutf7_to_utf8(string $string)

Decode a modified UTF-7 (as specified in RFC 2060, section 5.1.3) string to UTF-8.

> [!NOTE]
> This function is only available, if libcclient exports utf8_to_mutf7().

# Parameters

`string`  
A string encoded in modified UTF-7.

# Return Values

Returns `string` converted to UTF-8, .

# See Also

imap_utf8_to_mutf7
