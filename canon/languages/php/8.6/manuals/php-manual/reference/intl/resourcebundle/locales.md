<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle/locales.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ResourceBundle::getLocales

resourcebundle_locales

Get supported locales

# Description

    array ResourceBundle::getLocales(string $bundle)

    array resourcebundle_locales(string $bundle)

Get available locales from ResourceBundle name.

# Parameters

`bundle`  
Path of ResourceBundle for which to get available locales, or empty string for default locales list.

# Return Values

Returns the list of locales supported by the bundle, or `false` on failure.

# Examples

<div class="example">

<div class="title">

`resourcebundle_locales` example

</div>

```
<?php
$bundle = "/user/share/data/myapp";
echo implode(PHP_EOL, resourcebundle_locales($bundle));
?>

   
```

    es
    root

       

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$bundle = "/usr/share/data/myapp";
$r = new ResourceBundle( 'es', $bundle);
echo implode("\n", $r->getLocales($bundle));
?>

   
```

    es
    root

      

</div>

# See Also

`resourcebundle_get`
