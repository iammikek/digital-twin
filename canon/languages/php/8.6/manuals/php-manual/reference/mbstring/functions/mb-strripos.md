<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-strripos.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_strripos

Finds position of last occurrence of a string within another, case insensitive

# Description

    int mb_strripos(string $haystack, string $needle, [int $offset = 0], [string $encoding = null])

`mb_strripos` performs multi-byte safe `strripos` operation based on number of characters. `needle` position is counted from the beginning of `haystack`. First character's position is 0. Second character position is 1. Unlike `mb_strrpos`, `mb_strripos` is case-insensitive.

# Parameters

`haystack`  
The string from which to get the position of the last occurrence of `needle`.

`needle`  
The string to find in `haystack`.

`offset`  
May be specified to begin searching an arbitrary number of characters into the `haystack`. Negative values will stop searching at an arbitrary point prior to the end of the `haystack`.

`encoding`  

# Return Values

Return the numeric position of the last occurrence of `needle` in the `haystack` string, or `false` if `needle` is not found.

# Errors/Exceptions

- If `offset` is greater than the length of `haystack`, a `ValueError` will be thrown.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`strripos`, `strrpos`, `mb_strrpos`
