<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/filter-matches.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::filterMatches

locale_filter_matches

Checks if a language tag filter matches with locale

# Description

    bool Locale::filterMatches(string $languageTag, string $locale, [bool $canonicalize = false])

    bool locale_filter_matches(string $languageTag, string $locale, [bool $canonicalize = false])

Checks if a `languageTag` filter matches with `locale` according to RFC 4647's basic filtering algorithm

# Parameters

`languageTag`  
The language tag to check

`locale`  
The language range to check against

`canonicalize`  
If true, the arguments will be converted to canonical form before matching.

# Return Values

`true` if `locale` matches `languageTag` `false` otherwise.

# Examples

<div class="example">

<div class="title">

`locale_filter_matches` example

</div>

```
<?php
echo (locale_filter_matches('de-DEVA','de-DE', false)) ? "Matches" : "Does not match";
echo '; ';
echo (locale_filter_matches('de-DE_1996','de-DE', false)) ? "Matches" : "Does not match";
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
echo (Locale::filterMatches('de-DEVA','de-DE', false)) ? "Matches" : "Does not match";
echo '; ';
echo (Locale::filterMatches('de-DE-1996','de-DE', false)) ? "Matches" : "Does not match";
?>

   
```

</div>

    Does not match; Matches

      

# See Also

`locale_lookup`
