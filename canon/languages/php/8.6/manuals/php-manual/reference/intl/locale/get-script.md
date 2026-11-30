<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-script.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getScript

locale_get_script

Gets the script for the input locale

# Description

    string Locale::getScript(string $locale)

    string locale_get_script(string $locale)

Gets the script for the input locale.

# Parameters

`locale`  
The locale to extract the script code from

# Return Values

The script subtag for the locale or `null` if not present

# Examples

<div class="example">

<div class="title">

`locale_get_script` example

</div>

```
<?php
echo locale_get_script('sr-Cyrl');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getScript('sr-Cyrl');
?>

   
```

</div>

    Cyrl

      

# See Also

`locale_get_primary_language`, `locale_get_region`, `locale_get_all_variants`
