<!-- Source: PHP Documentation, php/doc-en, reference/iconv/functions/iconv-strlen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iconv_strlen

Returns the character count of string

# Description

    int iconv_strlen(string $string, [string $encoding = null])

In contrast to `strlen`, `iconv_strlen` counts the occurrences of characters in the given byte sequence `string` on the basis of the specified character set, the result of which is not necessarily identical to the length of the string in bytes.

# Parameters

`string`  
The string.

`encoding`  
If `encoding` parameter is omitted or `null`, `string` is assumed to be encoded in [iconv.internal_encoding](#iconv.configuration).

# Return Values

Returns the character count of `string`, as an integer, or `false` if an error occurs during the encoding.

# Changelog

| Version | Description                 |
|---------|-----------------------------|
| 8.0.0   | `encoding` is nullable now. |

# See Also

`grapheme_strlen`, `mb_strlen`, `strlen`
