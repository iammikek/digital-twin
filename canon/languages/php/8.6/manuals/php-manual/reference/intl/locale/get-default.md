<!-- Source: PHP Documentation, php/doc-en, reference/intl/locale/get-default.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Locale::getDefault

locale_get_default

Gets the default locale value from the INTL global 'default_locale'

# Description

    string Locale::getDefault()

    string locale_get_default()

Gets the default locale value. At the PHP initialization this value is set to 'intl.default_locale' value from `php.ini` if that value exists or from ICU's function uloc_getDefault().

# Parameters

# Return Values

The current runtime locale

# Examples

<div class="example">

<div class="title">

`locale_get_default` example

</div>

```
<?php
ini_set('intl.default_locale', 'de-DE');
echo locale_get_default();
echo '; ';
locale_set_default('fr');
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
ini_set('intl.default_locale', 'de-DE');
echo Locale::getDefault();
echo '; ';
Locale::setDefault('fr');
echo Locale::getDefault();
?>

   
```

</div>

    de-DE; fr

      

# See Also

`locale_set_default`
