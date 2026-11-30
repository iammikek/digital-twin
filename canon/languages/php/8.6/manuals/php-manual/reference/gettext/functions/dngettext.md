<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/dngettext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dngettext

Plural version of dgettext

# Description

    string dngettext(string $domain, string $singular, string $plural, int $count)

The `dngettext` function allows you to override the current `domain` for a single plural message lookup.

# Parameters

`domain`  
The domain

`singular`  

`plural`  

`count`  

# Return Values

A `string` on success.

# Errors/Exceptions

Throws a ValueError if `domain` is the empty `string` or longer than 1024 bytes.

Throws a ValueError if `singular` or `plural` is longer than 4096 bytes.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now throws a ValueError if `domain` is the empty `string`. |
| 8.0.0 | Now throws a ValueError if an argument is too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# See Also

`ngettext`
