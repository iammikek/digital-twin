<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ereg-search-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ereg_search_init

Setup string and regular expression for a multibyte regular expression match

# Description

    bool mb_ereg_search_init(string $string, [string $pattern = null], [string $options = null])

`mb_ereg_search_init` sets `string` and `pattern` for a multibyte regular expression. These values are used for `mb_ereg_search`, `mb_ereg_search_pos`, and `mb_ereg_search_regs`.

# Parameters

`string`  
The search string.

`pattern`  
The search pattern.

`options`  
The search option. See `mb_regex_set_options` for explanation.

# Return Values

# Changelog

| Version | Description                               |
|---------|-------------------------------------------|
| 8.0.0   | `pattern` and `options` are nullable now. |

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg_search_regs`
