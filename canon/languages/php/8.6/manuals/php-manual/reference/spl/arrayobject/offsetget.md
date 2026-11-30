<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/offsetget.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::offsetGet

Returns the value at the specified index

# Description

    mixed ArrayObject::offsetGet(mixed $key)

# Parameters

`key`  
The index with the value.

# Return Values

The value at the specified index or `null`.

# Errors/Exceptions

Produces an `E_NOTICE` error message when the specified index does not exist.

# Examples

<div class="example">

<div class="title">

ArrayObject::offsetGet example

</div>

```
<?php
$arrayobj = new ArrayObject(array('zero', 7, 'example'=>'e.g.'));
var_dump($arrayobj->offsetGet(1));
var_dump($arrayobj->offsetGet('example'));
var_dump($arrayobj->offsetExists('notfound'));
?>

    
```

    int(7)
    string(4) "e.g."
    bool(false)

        

</div>
