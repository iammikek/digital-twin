<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ereg-search-getregs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ereg_search_getregs

Retrieve the result from the last multibyte regular expression match

# Description

    array mb_ereg_search_getregs()

Retrieve the result from the last multibyte regular expression match

# Parameters

# Return Values

An `array` including the sub-string of matched part by last `mb_ereg_search`, `mb_ereg_search_pos`, `mb_ereg_search_regs`. If there are some matches, the first element will have the matched sub-string, the second element will have the first part grouped with brackets, the third element will have the second part grouped with brackets, and so on. It returns `false` on error.

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg_search_init`
