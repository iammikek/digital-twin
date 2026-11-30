<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-display-language.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getDisplayLanguage

locale_get_display_language

Returns an appropriately localized display name for language of the inputlocale

# Description

    string Locale::getDisplayLanguage(string $locale, [string $displayLocale = null])

    string locale_get_display_language(string $locale, [string $displayLocale = null])

Returns an appropriately localized display name for language of the input locale. If is `null` then the default locale is used.

# Parameters

`locale`  
The locale to return a display language for

`displayLocale`  
Optional format locale to use to display the language name

# Return Values

Display name of the language for the `locale` in the format appropriate for `displayLocale`, .

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.0.0   | `displayLocale` is nullable now. |

# Examples

<div class="example">

<div class="title">

`locale_get_display_language` example

</div>

```
<?php
echo locale_get_display_language('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo locale_get_display_language('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo locale_get_display_language('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getDisplayLanguage('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo Locale::getDisplayLanguage('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo Locale::getDisplayLanguage('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

    Slovenian;
    slov\xc3\xa8ne;
    Slowenisch

      

# See Also

`locale_get_display_name`, `locale_get_display_script`, `locale_get_display_region`, `locale_get_display_variant`
