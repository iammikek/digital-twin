<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/dcgettext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dcgettext

Overrides the domain for a single lookup

# Description

    string dcgettext(string $domain, string $message, int $category)

This function allows you to override the current domain for a single message lookup.

# Parameters

`domain`  
The domain

`message`  
The message

`category`  
The category

# Return Values

A `string` on success.

# Errors/Exceptions

Throws a ValueError if `domain` is the empty `string` or longer than 1024 bytes.

Throws a ValueError if `message` is longer than 4096 bytes.

Throws a ValueError if `category` is `LC_ALL`.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Now throws a ValueError if `domain` is the empty `string` or `category` is `LC_ALL`. |
| 8.0.0 | Now throws a ValueError if an argument is too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# See Also

`gettext`
