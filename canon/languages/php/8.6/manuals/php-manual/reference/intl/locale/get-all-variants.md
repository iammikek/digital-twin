<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-all-variants.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getAllVariants

locale_get_all_variants

Gets the variants for the input locale

# Description

    array Locale::getAllVariants(string $locale)

    array locale_get_all_variants(string $locale)

Gets the variants for the input locale

# Parameters

`locale`  
The locale to extract the variants from

# Return Values

The `array` containing the list of all variants subtag for the locale or `null` if not present

# Examples

<div class="example">

<div class="title">

`locale_get_all_variants` example

</div>

```
<?php
$arr = locale_get_all_variants('sl_IT_NEDIS_ROJAZ_1901');
var_export( $arr );
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
 $arr = Locale::getAllVariants('sl_IT_NEDIS_ROJAZ_1901');
 var_export( $arr );
?>

   
```

</div>

    array (
        0 => 'NEDIS',
        1 => 'ROJAZ',
        2 => '1901',
    )

      

# See Also

`locale_get_primary_language`, `locale_get_script`, `locale_get_region`
