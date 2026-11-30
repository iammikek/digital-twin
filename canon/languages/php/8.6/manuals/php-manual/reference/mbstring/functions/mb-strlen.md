<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-strlen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_strlen

Get string length

# Description

    int mb_strlen(string $string, [string $encoding = null])

Gets the length of a `string`.

# Parameters

`string`  
The `string` being checked for length.

`encoding`  

# Return Values

Returns the number of characters in `string` `string` having character encoding `encoding`. A multi-byte character is counted as 1.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`mb_internal_encoding`, `grapheme_strlen`, `iconv_strlen`, `strlen`
