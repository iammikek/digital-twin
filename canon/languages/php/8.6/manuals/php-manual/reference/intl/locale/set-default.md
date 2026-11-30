<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/set-default.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::setDefault

locale_set_default

Sets the default runtime locale

# Description

    true Locale::setDefault(string $locale)

    true locale_set_default(string $locale)

Sets the default runtime locale to `locale`. This changes the value of INTL global 'default_locale' locale identifier. UAX \#35 extensions are accepted.

# Parameters

`locale`  
Is a BCP 47 compliant language tag.

# Return Values

Returns `true`.

# Examples

<div class="example">

<div class="title">

`locale_set_default` example

</div>

```
<?php
locale_set_default('de-DE');
echo locale_get_default();
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
Locale::setDefault('de-DE');
echo Locale::getDefault();
?>

   
```

</div>

    de-DE

      

# See Also

`locale_get_default`
