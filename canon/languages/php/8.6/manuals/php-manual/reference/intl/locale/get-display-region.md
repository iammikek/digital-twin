<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-display-region.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getDisplayRegion

locale_get_display_region

Returns an appropriately localized display name for region of the input locale

# Description

    string Locale::getDisplayRegion(string $locale, [string $displayLocale = null])

    string locale_get_display_region(string $locale, [string $displayLocale = null])

Returns an appropriately localized display name for region of the input locale. If is `null` then the default locale is used.

# Parameters

`locale`  
The locale to return a display region for.

`displayLocale`  
Optional format locale to use to display the region name

# Return Values

Display name of the region for the `locale` in the format appropriate for `displayLocale`, .

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.0.0   | `displayLocale` is nullable now. |

# Examples

<div class="example">

<div class="title">

`locale_get_display_region` example

</div>

```
<?php
echo locale_get_display_region('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo locale_get_display_region('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo locale_get_display_region('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getDisplayRegion('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo Locale::getDisplayRegion('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo Locale::getDisplayRegion('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

    Italy;
    Italie;
    Italien

      

# See Also

`locale_get_display_name`, `locale_get_display_language`, `locale_get_display_script`, `locale_get_display_variant`
