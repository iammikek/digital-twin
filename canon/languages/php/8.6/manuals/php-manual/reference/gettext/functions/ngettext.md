<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/ngettext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ngettext

Plural version of gettext

# Description

    string ngettext(string $singular, string $plural, int $count)

The plural version of `gettext`. Some languages have more than one form for plural messages dependent on the count.

# Parameters

`singular`  
The singular message ID.

`plural`  
The plural message ID.

`count`  
The number (e.g. item count) to determine the translation for the respective grammatical number.

# Return Values

Returns correct plural form of message identified by `singular` and `plural` for count `count`.

# Errors/Exceptions

Throws a ValueError if `singular` or `plural` is longer than 4096 bytes.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if an argument is too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`ngettext` example

</div>

```
<?php

setlocale(LC_ALL, 'cs_CZ');
printf(ngettext("%d window", "%d windows", 1), 1); // 1 okno
printf(ngettext("%d window", "%d windows", 2), 2); // 2 okna
printf(ngettext("%d window", "%d windows", 5), 5); // 5 oken

?>

    
```

</div>
