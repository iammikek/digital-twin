<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/lookup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::lookup

locale_lookup

Searches the language tag list for the best match to the language

# Description

    string Locale::lookup(array $languageTag, string $locale, [bool $canonicalize = false], [string $defaultLocale = null])

    string locale_lookup(array $languageTag, string $locale, [bool $canonicalize = false], [string $defaultLocale = null])

Searches the items in `languageTag` for the best match to the language range specified in `locale` according to RFC 4647's lookup algorithm.

# Parameters

`languageTag`  
An `array` containing a list of language tags to compare to `locale`. Maximum 100 items allowed.

`locale`  
The locale to use as the language range when matching.

`canonicalize`  
If true, the arguments will be converted to canonical form before matching.

`defaultLocale`  
The locale to use if no match is found.

# Return Values

The closest matching language tag or default value.

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 7.4.0   | `defaultLocale` is nullable now. |

# Examples

<div class="example">

<div class="title">

`locale_lookup` example

</div>

```
<?php
$arr = array(
    'de-DEVA',
    'de-DE-1996',
    'de',
    'de-De'
);
echo locale_lookup($arr, 'de-DE-1996-x-prv1-prv2', true, 'en_US');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$arr = array(
    'de-DEVA',
    'de-DE-1996',
    'de',
    'de-De'
);
echo Locale::lookup($arr, 'de-DE-1996-x-prv1-prv2', true, 'en_US');
?>

   
```

</div>

    de_de_1996

      

# See Also

`locale_filter_matches`
