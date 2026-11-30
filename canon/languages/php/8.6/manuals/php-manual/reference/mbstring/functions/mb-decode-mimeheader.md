<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-decode-mimeheader.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_decode_mimeheader

Decode string in MIME header field

# Description

    string mb_decode_mimeheader(string $string)

Decodes encoded-word `string` `string` in MIME header.

# Parameters

`string`  
The `string` being decoded.

# Return Values

The decoded `string` in internal character encoding.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Underscores are converted to spaces as specified by [RFC 2047](https://datatracker.ietf.org/doc/html/rfc2047). |

# See Also

`mb_encode_mimeheader`
