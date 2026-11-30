<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-strstr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_strstr

Finds first occurrence of a string within another

# Description

    string mb_strstr(string $haystack, string $needle, [bool $before_needle = false], [string $encoding = null])

`mb_strstr` finds the first occurrence of `needle` in `haystack` and returns the portion of `haystack`. If `needle` is not found, it returns `false`.

# Parameters

`haystack`  
The string from which to get the first occurrence of `needle`

`needle`  
The string to find in `haystack`

`before_needle`  
Determines which portion of `haystack` this function returns. If set to `true`, it returns all of `haystack` from the beginning to the first occurrence of `needle` (excluding needle). If set to `false`, it returns all of `haystack` from the first occurrence of `needle` to the end (including needle).

`encoding`  

# Return Values

Returns the portion of `haystack`, or `false` if `needle` is not found.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.2 | On invalid strings (those with encoding errors) and on `SJIS-mac` (MacJapanese) strings, the portion of `haystack` returned when `before_needle` is `true` is now determined from the same character indices as the other mbstring functions. |

# See Also

`stristr`, `strstr`, `mb_stristr`
