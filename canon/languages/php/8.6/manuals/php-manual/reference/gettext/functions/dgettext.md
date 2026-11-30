<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/dgettext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dgettext

Override the current domain

# Description

    string dgettext(string $domain, string $message)

The `dgettext` function allows you to override the current `domain` for a single message lookup.

# Parameters

`domain`  
The domain

`message`  
The message

# Return Values

A `string` on success.

# Errors/Exceptions

Throws a ValueError if `domain` is the empty `string` or longer than 1024 bytes.

Throws a ValueError if `message` is longer than 4096 bytes.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now throws a ValueError if `domain` is the empty `string`. |
| 8.0.0 | Now throws a ValueError if an argument is too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# See Also

`gettext`
