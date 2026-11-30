<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-utf7-encode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_utf7_encode

Converts ISO-8859-1 string to modified UTF-7 text

# Description

    string imap_utf7_encode(string $string)

Converts `string` to modified UTF-7 text.

This is needed to encode mailbox names that contain certain characters which are not in range of printable ASCII characters.

# Parameters

`string`  
An ISO-8859-1 string.

# Return Values

Returns `string` encoded with the modified UTF-7 encoding as defined in [RFC 2060](https://datatracker.ietf.org/doc/html/rfc2060), section 5.1.3.

# See Also

`imap_utf7_decode`
