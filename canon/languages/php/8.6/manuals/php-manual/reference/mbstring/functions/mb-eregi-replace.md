<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-eregi-replace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_eregi_replace

Replace regular expression with multibyte support ignoring case

# Description

    string mb_eregi_replace(string $pattern, string $replacement, string $string, [string $options = null])

Scans `string` for matches to `pattern`, then replaces the matched text with `replacement`.

# Parameters

`pattern`  
The regular expression pattern. Multibyte characters may be used. The case will be ignored.

`replacement`  
The replacement text.

`string`  
The searched `string`.

`options`  
The search option. See `mb_regex_set_options` for explanation.

# Return Values

The resultant `string` or `false` on error. If `string` is not valid for the current encoding, `null` is returned.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `options` is nullable now. |
| 7.1.0 | The function checks whether `string` is valid for the current encoding. |
| 7.1.0 | The `e` modifier has been deprecated. |

# Notes

# See Also

`mb_regex_encoding`, `mb_ereg_replace`
