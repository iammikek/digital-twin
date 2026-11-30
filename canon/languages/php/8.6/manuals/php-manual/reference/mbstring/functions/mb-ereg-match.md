<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ereg-match.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ereg_match

Regular expression match for multibyte string

# Description

    bool mb_ereg_match(string $pattern, string $string, [string $options = null])

A regular expression match for a multibyte string

> [!NOTE]
> `pattern` is only matched at the beginning of `string`.

# Parameters

`pattern`  
The regular expression pattern.

`string`  
The `string` being evaluated.

`options`  
The search option. See `mb_regex_set_options` for explanation.

# Return Values

Returns `true` if `string` matches the regular expression `pattern`, `false` if not.

# Changelog

| Version | Description                |
|---------|----------------------------|
| 8.0.0   | `options` is nullable now. |

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg`
