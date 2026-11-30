<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-utf8-to-mutf7.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_utf8_to_mutf7

Encode a UTF-8 string to modified UTF-7

# Description

    string imap_utf8_to_mutf7(string $string)

Encode a UTF-8 string to modified UTF-7 (as specified in RFC 2060, section 5.1.3).

> [!NOTE]
> This function is only available, if libcclient exports utf8_to_mutf7().

# Parameters

`string`  
A UTF-8 encoded string.

# Return Values

Returns `string` converted to modified UTF-7, .

# See Also

imap_mutf7_to_utf8
