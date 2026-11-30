<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-str-split.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_str_split

Given a multibyte string, return an array of its characters

# Description

    array mb_str_split(string $string, [int $length = 1], [string $encoding = null])

This function will return an array of strings, it is a version of `str_split` with support for encodings of variable character size as well as fixed-size encodings of 1,2 or 4 byte characters. If the `length` parameter is specified, the string is broken down into chunks of the specified length in characters (not bytes). The `encoding` parameter can be optionally specified and it is good practice to do so.

# Parameters

`string`  
The `string` to split into characters or chunks.

`length`  
If specified, each element of the returned array will be composed of multiple characters instead of a single character.

`encoding`  
A string specifying one of the [supported encodings](#mbstring.supported-encodings).

# Return Values

`mb_str_split` returns an array of strings.

# Errors/Exceptions

# Changelog

| Version | Description                                         |
|---------|-----------------------------------------------------|
| 8.0.0   | This function no longer returns `false` on failure. |

# See Also

`str_split`, `grapheme_str_split`, `explode`
