<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/parse-locale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::parseLocale

locale_parse

Returns a key-value array of locale ID subtag elements

# Description

    array Locale::parseLocale(string $locale)

    array locale_parse(string $locale)

Returns a key-value array of locale ID subtag elements.

# Parameters

`locale`  
The locale to extract the subtag array from. Note: The 'variant' and 'private' subtags can take maximum 15 values whereas 'extlang' can take maximum 3 values. If an empty string is passed, the value returned by `locale_get_default` is used instead.

# Return Values

Returns an array containing a list of key-value pairs, where the keys identify the particular locale ID subtags, and the values are the associated subtag values. The array will be ordered as the locale id subtags e.g. in the locale id if variants are `-varX-varY-varZ` then the returned array will have `variant0=>varX`, `variant1=>varY`, `variant2=>varZ`.

# Examples

<div class="example">

<div class="title">

`locale_parse` example

</div>

```
<?php
$arr = locale_parse('sl-Latn-IT-nedis');
if ($arr) {
    foreach ($arr as $key => $value) {
        echo "$key : $value , ";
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
$arr = Locale::parseLocale('sl-Latn-IT-nedis');
if ($arr) {
    foreach ($arr as $key => $value) {
        echo "$key : $value , ";
    }
}
?>

   
```

</div>

    language : sl , script : Latn , region : IT , variant0 : NEDIS ,

      

<div class="example">

<div class="title">

Empty string uses the default locale

</div>

```
<?php
locale_set_default('fr-Latn-FR');
$arr = locale_parse('');
if ($arr) {
    foreach ($arr as $key => $value) {
        echo "$key : $value , ";
    }
}
?>

   
```

</div>

    language : fr , script : Latn , region : FR ,

      

# See Also

`locale_compose`, `locale_get_default`, `locale_set_default`
