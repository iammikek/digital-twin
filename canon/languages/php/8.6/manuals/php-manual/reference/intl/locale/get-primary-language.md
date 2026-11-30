<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-primary-language.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getPrimaryLanguage

locale_get_primary_language

Gets the primary language for the input locale

# Description

    string Locale::getPrimaryLanguage(string $locale)

    string locale_get_primary_language(string $locale)

Gets the primary language for the input locale

# Parameters

`locale`  
The locale to extract the primary language code from

# Return Values

The language code associated with the language.

# Examples

<div class="example">

<div class="title">

`locale_get_primary_language` example

</div>

```
<?php
echo locale_get_primary_language('zh-Hant');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo Locale::getPrimaryLanguage('zh-Hant');
?>

   
```

</div>

    zh

      

# See Also

`locale_get_script`, `locale_get_region`, `locale_get_all_variants`
