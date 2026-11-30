<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-region.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getRegion

locale_get_region

Gets the region for the input locale

# Description

    string Locale::getRegion(string $locale)

    string locale_get_region(string $locale)

Gets the region for the input locale.

# Parameters

`locale`  
The locale to extract the region code from

# Return Values

The region subtag for the locale or `null` if not present

# Examples

<div class="example">

<div class="title">

`locale_get_region` example

</div>

```
<?php
echo locale_get_region('de-CH-1901');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getRegion('de-CH-1901');
?>

   
```

</div>

    CH

      

# See Also

`locale_get_primary_language`, `locale_get_script`, `locale_get_all_variants`
