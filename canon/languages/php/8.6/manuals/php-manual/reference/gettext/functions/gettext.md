<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/gettext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gettext

Lookup a message in the current domain

# Description

    string gettext(string $message)

Looks up a message in the current domain.

# Parameters

`message`  
The message being translated.

# Return Values

Returns a translated `string` if one is found in the translation table, or the submitted message if not found.

# Errors/Exceptions

Throws a ValueError if `message` is longer than 4096 bytes.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if an argument is too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`gettext`-check

</div>

```
<?php
// Set language to German
putenv('LC_ALL=de_DE');
setlocale(LC_ALL, 'de_DE');

// Specify location of translation tables
bindtextdomain("myPHPApp", "./locale");

// Choose domain
textdomain("myPHPApp");

// Translation is looking for in ./locale/de_DE/LC_MESSAGES/myPHPApp.mo now

// Print a test message
echo gettext("Welcome to My PHP Application");

// Or use the alias _() for gettext()
echo _("Have a nice day");
?>

    
```

</div>

# Notes

> [!NOTE]
> You may use the underscore character '\_' as an alias to this function.

> [!NOTE]
> Setting a language isn't enough for some systems and the `putenv` should be used to define the current locale.

# See Also

`_`, `setlocale`
