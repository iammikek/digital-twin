<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle/create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ResourceBundle::create

resourcebundle_create

ResourceBundle::\_\_construct

Create a resource bundle

# Description

(method)

    ResourceBundle ResourceBundle::create(string $locale, string $bundle, [bool $fallback = true])

    ResourceBundle resourcebundle_create(string $locale, string $bundle, [bool $fallback = true])

(constructor):

<div data-wrapper="1" role="ResourceBundle">

public

</div>

<div data-wrapper="1" role="ResourceBundle">

ResourceBundle::\_\_construct

</div>

<div data-wrapper="1" role="ResourceBundle">

string

</div>

<div data-wrapper="1" role="ResourceBundle">

null

</div>

<div data-wrapper="1" role="ResourceBundle">

locale

</div>

<div data-wrapper="1" role="ResourceBundle">

string

</div>

<div data-wrapper="1" role="ResourceBundle">

null

</div>

<div data-wrapper="1" role="ResourceBundle">

bundle

</div>

<div data-wrapper="1" role="ResourceBundle">

bool

</div>

<div data-wrapper="1" role="ResourceBundle">

fallback

</div>

<div data-wrapper="1" role="ResourceBundle">

true

</div>

Creates a resource bundle.

# Parameters

`locale`  
Locale for which the resources should be loaded (locale name, e.g. en_CA).

`bundle`  
The directory where the data is stored or the name of the .dat file.

`fallback`  
Whether locale should match exactly or fallback to parent locale is allowed.

# Return Values

Returns `ResourceBundle` object or `null` on error.

# Examples

<div class="example">

<div class="title">

`resourcebundle_create` example

</div>

```
<?php
$r = resourcebundle_create( 'es', "/usr/share/data/myapp");
echo $r['teststring'];
?>

   
```

</div>

<div class="example">

<div class="title">

`ResourceBundle::create` example

</div>

```
<?php
$r = ResourceBundle::create( 'es', "/usr/share/data/myapp");
echo $r['teststring'];
?>

   
```

</div>

    ¡Hola, mundo!

      

# See Also

`resourcebundle_get`
