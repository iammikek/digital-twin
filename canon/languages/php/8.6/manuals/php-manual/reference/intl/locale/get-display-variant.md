<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-display-variant.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getDisplayVariant

locale_get_display_variant

Returns an appropriately localized display name for variants of the input locale

# Description

    string Locale::getDisplayVariant(string $locale, [string $displayLocale = null])

    string locale_get_display_variant(string $locale, [string $displayLocale = null])

Returns an appropriately localized display name for variants of the input locale. If is `null` then the default locale is used.

# Parameters

`locale`  
The locale to return a display variant for

`displayLocale`  
Optional format locale to use to display the variant name

# Return Values

Display name of the variant for the `locale` in the format appropriate for `displayLocale`, .

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.0.0   | `displayLocale` is nullable now. |

# Examples

<div class="example">

<div class="title">

`locale_get_display_variant` example

</div>

```
    
<?php
echo locale_get_display_variant('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo locale_get_display_variant('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo locale_get_display_variant('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getDisplayVariant('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo Locale::getDisplayVariant('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo Locale::getDisplayVariant('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

    Natisone dialect;
    dialecte de Natisone;
    NEDIS
      
      

# See Also

`locale_get_display_name`, `locale_get_display_language`, `locale_get_display_script`, `locale_get_display_region`
