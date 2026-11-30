<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ResourceBundle::get

resourcebundle_get

Get data from the bundle

# Description

    ResourceBundle ResourceBundle::get(string $index, [bool $fallback = true])

    ResourceBundle resourcebundle_get(ResourceBundle $bundle, string $index, [bool $fallback = true])

Get the data from the bundle by index or string key.

# Parameters

`bundle`  
`ResourceBundle` object.

`index`  
Data index, must be string or integer.

`fallback`  
Whether locale should match exactly or fallback to parent locale is allowed.

# Return Values

Returns the data located at the index or `null` on error. Strings, integers and binary data strings are returned as corresponding PHP types, integer array is returned as PHP array. Complex types are returned as `ResourceBundle` object.

# Errors/Exceptions

A TypeError is thrown if the offset type is invalid.

A ValueError is thrown if if `index` is a `string` and is empty or is a `int` and does not fit into a 32 bit integer type.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | A TypeError is thrown if the offset type is invalid. A ValueError is thrown if if `index` is a `string` and is empty or is a `int` and does not fit into a 32 bit integer type. |

# Examples

<div class="example">

<div class="title">

`resourcebundle_get` example

</div>

```
<?php
$r = resourcebundle_create( 'es', "/usr/share/data/myapp");
echo resourcebundle_get($r, 'somestring');
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$r = new ResourceBundle( 'es', "/usr/share/data/myapp");
echo $r->get('somestring');
?>

   
```

    ?Hola, mundo!

      

</div>

# See Also

`resourcebundle_count`
