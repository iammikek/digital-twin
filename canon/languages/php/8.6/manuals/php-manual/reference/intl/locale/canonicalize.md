<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/canonicalize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::canonicalize

locale_canonicalize

Canonicalize the locale string

# Description

    string Locale::canonicalize(string $locale)

Canonicalizes the passed locale string to ICU format.

This does not necessarily indicate or return a valid locale. It is only a version of the input that has been canonicalized according to ICU rules.

The behavior of this function depends on the version of ICU PHP is using (`INTL_ICU_VERSION`).

# Parameters

`locale`  
Original locale string.

# Return Values

Canonicalized locale string.

# Examples

<div class="example">

<div class="title">

`locale_canonicalize` example

</div>

```
echo Locale::canonicalize('en-US.utf8') . "\n";
echo Locale::canonicalize('totally-not-valid') . "\n";

   
```

</div>

    en_US
    totally_NOT_VALID
