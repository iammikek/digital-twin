<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ereg-search-setpos.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ereg_search_setpos

Set start point of next regular expression match

# Description

    bool mb_ereg_search_setpos(int $offset)

`mb_ereg_search_setpos` sets the starting point of a match for `mb_ereg_search`.

# Parameters

`offset`  
The position to set. If it is negative, it counts from the end of the string.

# Return Values

# Changelog

| Version | Description                                    |
|---------|------------------------------------------------|
| 7.1.0   | Support for negative `offset`s has been added. |

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg_search_init`
