<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/bind-textdomain-codeset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bind_textdomain_codeset

Specify or get the character encoding in which the messages from the DOMAIN message catalog will be returned

# Description

    string bind_textdomain_codeset(string $domain, [string $codeset = null])

`bind_textdomain_codeset` allows to set or get the encoding in which messages from `domain` will be returned by `gettext` and similar functions.

# Parameters

`domain`  
The domain.

`codeset`  
The code set. If `null`, the currently set encoding is returned.

# Return Values

Returns the encoding currently set for `domain`, or `false` if none has been set or on failure. On musl prior to 1.2.6, `false` is always returned.

# Errors/Exceptions

Throws a ValueError if `domain` is the empty `string` or longer than 1024 bytes.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now throws a ValueError if `domain` is the empty `string`. |
| 8.4.0 | `codeset` is optional now. Previously, the parameter always had to be specified. |
| 8.0.3 | `codeset` is nullable now. Previously, it was not possible to retrieve the currently set encoding. |
| 8.0.0 | Now throws a ValueError if `domain` is too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# Notes

> [!NOTE]
> The `bind_textdomain_codeset` information is maintained per process, not per thread.
