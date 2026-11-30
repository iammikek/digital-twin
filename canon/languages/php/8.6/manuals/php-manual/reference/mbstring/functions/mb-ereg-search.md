<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ereg-search.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ereg_search

Multibyte regular expression match for predefined multibyte string

# Description

    bool mb_ereg_search([string $pattern = null], [string $options = null])

Performs a multibyte regular expression match for a predefined multibyte string.

# Parameters

`pattern`  
The search pattern.

`options`  
The search option. See `mb_regex_set_options` for explanation.

# Return Values

`mb_ereg_search` returns `true` if the multibyte string matches with the regular expression, or `false` otherwise. The `string` for matching is set by `mb_ereg_search_init`. If `pattern` is not specified, the previous one is used.

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 8.0.0   | `pattern` and `options` are nullable now. |

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg_search_init`
