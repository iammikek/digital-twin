<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-8bit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_8bit

Convert an 8bit string to a quoted-printable string

# Description

    string imap_8bit(string $string)

Convert an 8bit string to a quoted-printable string (according to [RFC2045](https://datatracker.ietf.org/doc/html/rfc2045), section 6.7).

# Parameters

`string`  
The 8bit string to convert

# Return Values

Returns a quoted-printable string, .

# See Also

`imap_qprint`
