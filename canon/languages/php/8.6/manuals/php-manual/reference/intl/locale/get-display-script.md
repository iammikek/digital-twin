<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-display-script.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getDisplayScript

locale_get_display_script

Returns an appropriately localized display name for script of the input locale

# Description

    string Locale::getDisplayScript(string $locale, [string $displayLocale = null])

    string locale_get_display_script(string $locale, [string $displayLocale = null])

Returns an appropriately localized display name for script of the input locale. If is `null` then the default locale is used.

# Parameters

`locale`  
The locale to return a display script for

`displayLocale`  
Optional format locale to use to display the script name

# Return Values

Display name of the script for the `locale` in the format appropriate for `displayLocale`, .

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.0.0   | `displayLocale` is nullable now. |

# Examples

<div class="example">

<div class="title">

`locale_get_display_script` example

</div>

```
<?php
echo locale_get_display_script('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo locale_get_display_script('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo locale_get_display_script('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getDisplayScript('sl-Latn-IT-nedis', 'en');
echo ";\n";
echo Locale::getDisplayScript('sl-Latn-IT-nedis', 'fr');
echo ";\n";
echo Locale::getDisplayScript('sl-Latn-IT-nedis', 'de');
?>

   
```

</div>

    Latin;
    latin;
    Lateinisch

      

# See Also

`locale_get_display_name`, `locale_get_display_language`, `locale_get_display_region`, `locale_get_display_variant`
