<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ereg-search-regs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ereg_search_regs

Returns the matched part of a multibyte regular expression

# Description

    array mb_ereg_search_regs([string $pattern = null], [string $options = null])

Returns the matched part of a multibyte regular expression.

# Parameters

`pattern`  
The search pattern.

`options`  
The search option. See `mb_regex_set_options` for explanation.

# Return Values

`mb_ereg_search_regs` executes the multibyte regular expression match, and if there are some matched part, it returns an `array` including substring of matched part as first element, the first grouped part with brackets as second element, the second grouped part as third element, and so on. It returns `false` on error.

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 8.0.0   | `pattern` and `options` are nullable now. |

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg_search_init`
