<!-- Source: PHP Documentation, php/doc-en, reference/imap/functions/imap-base64.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

imap_base64

Decode BASE64 encoded text

# Description

    string imap_base64(string $string)

Decodes the given BASE-64 encoded `string`.

# Parameters

`string`  
The encoded text

# Return Values

Returns the decoded message as a string, .

# See Also

`imap_binary`, `base64_encode`, `base64_decode`, [RFC2045](https://datatracker.ietf.org/doc/html/rfc2045), Section 6.8
