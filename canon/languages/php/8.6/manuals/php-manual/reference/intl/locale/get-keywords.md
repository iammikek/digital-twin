<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-keywords.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getKeywords

locale_get_keywords

Gets the keywords for the input locale

# Description

    array Locale::getKeywords(string $locale)

    array locale_get_keywords(string $locale)

Gets the keywords for the input locale.

# Parameters

`locale`  
The locale to extract the keywords from. If an empty string is passed, the value returned by `locale_get_default` is used instead.

# Return Values

Associative `array` containing the keyword-value pairs for this locale, `null` if the locale has no keywords, or `false` on failure.

# Examples

<div class="example">

<div class="title">

`locale_get_keywords` example

</div>

```
<?php
$keywords_arr = locale_get_keywords('de_DE@currency=EUR;collation=PHONEBOOK');
if (is_array($keywords_arr)) {
    foreach ($keywords_arr as $key => $value) {
        echo "$key = $value\n";
    }
}
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$keywords_arr = Locale::getKeywords('de_DE@currency=EUR;collation=PHONEBOOK');
if (is_array($keywords_arr)) {
    foreach ($keywords_arr as $key => $value) {
        echo "$key = $value\n";
    }
}
?>

   
```

</div>

    collation = PHONEBOOK
    currency = EUR

      

# See Also

`locale_get_all_variants`, `locale_get_default`, `locale_set_default`
