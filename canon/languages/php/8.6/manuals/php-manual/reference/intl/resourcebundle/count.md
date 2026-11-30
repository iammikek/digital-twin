<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ResourceBundle::count

resourcebundle_count

Get number of elements in the bundle

# Description

    int ResourceBundle::count()

    int resourcebundle_count(ResourceBundle $bundle)

Get the number of elements in the bundle.

# Parameters

`bundle`  
`ResourceBundle` object.

# Return Values

Returns number of elements in the bundle.

# Examples

<div class="example">

<div class="title">

`resourcebundle_count` example

</div>

```
<?php
$r = resourcebundle_create( 'es', "/usr/share/data/myapp");
echo resourcebundle_count($r);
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
echo $r->count();
?>

   
```

    42

      

</div>

# See Also

`resourcebundle_get`
