<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-stristr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_stristr

Finds first occurrence of a string within another, case insensitive

# Description

    string mb_stristr(string $haystack, string $needle, [bool $before_needle = false], [string $encoding = null])

`mb_stristr` finds the first occurrence of `needle` in `haystack` and returns the portion of `haystack`. Unlike `mb_strstr`, `mb_stristr` is case-insensitive. If `needle` is not found, it returns `false`.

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
|---------|-------------|

# See Also

`stristr`, `strstr`, `mb_strstr`
