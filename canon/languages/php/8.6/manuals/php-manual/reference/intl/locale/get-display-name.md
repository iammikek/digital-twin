<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-display-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getDisplayName

locale_get_display_name

Returns an appropriately localized display name for the input locale

# Description

    string Locale::getDisplayName(string $locale, [string $displayLocale = null])

    string locale_get_display_name(string $locale, [string $displayLocale = null])

Returns an appropriately localized display name for the input locale. If `locale` is `null` then the default locale is used.

# Parameters

`locale`  
The locale to return a display name for.

`displayLocale`  
optional format locale

# Return Values

Display name of the locale in the format appropriate for `displayLocale`, .

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.0.0   | `displayLocale` is nullable now. |

# Examples

<div class="example">

<div class="title">

`locale_get_display_name` example

</div>

```
<?php
echo locale_get_display_name('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo locale_get_display_name('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo locale_get_display_name('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getDisplayName('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo Locale::getDisplayName('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo Locale::getDisplayName('sl-Latn-IT-nedis', 'de');
?>

   
```

    Slovenian (Latin, Italy, Natisone dialect);
    slovène (latin, Italie, dialecte de Natisone);
    Slowenisch (Lateinisch, Italien, Natisone-Dialekt)

       

</div>

# See Also

`locale_get_display_language`, `locale_get_display_script`, `locale_get_display_region`, `locale_get_display_variant`
