<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::offsetExists

Returns whether the requested index exists

# Description

    bool ArrayObject::offsetExists(mixed $key)

# Parameters

`key`  
The index being checked.

# Return Values

`true` if the requested index exists, otherwise `false`

# Examples

<div class="example">

<div class="title">

ArrayObject::offsetExists example

</div>

```
<?php
$arrayobj = new ArrayObject(array('zero', 'one', 'example'=>'e.g.'));
var_dump($arrayobj->offsetExists(1));
var_dump($arrayobj->offsetExists('example'));
var_dump($arrayobj->offsetExists('notfound'));
?>

    
```

    bool(true)
    bool(true)
    bool(false)

        

</div>
