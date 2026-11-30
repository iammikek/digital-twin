<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/isrighttoleft.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::isRightToLeft

locale_is_right_to_left

Check whether a locale uses a right-to-left writing system

# Description

    bool Locale::isRightToLeft([string $locale = ""])

    bool locale_is_right_to_left(string $locale = "")

Determines whether a locale uses a right-to-left writing system.

This method relies on the ICU library and evaluates the dominant script associated with the locale.

# Parameters

`locale`  
The locale identifier. If empty, the default locale is used.

# Return Values

Returns `true` if the locale uses a right-to-left writing system, or `false` otherwise.

# Changelog

| Version | Description                  |
|---------|------------------------------|
| 8.5.0   | Added Locale::isRightToLeft. |

# Examples

<div class="example">

<div class="title">

Checking text direction for a locale

</div>

```
<?php

var_dump(Locale::isRightToLeft('en-US'));
var_dump(Locale::isRightToLeft('ar'));

   
```

    bool(false)
    bool(true)

       

</div>
