<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/find.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::find

Attempts to find a value's index

# Description

    mixed Ds\Vector::find(mixed $value)

Returns the index of the `value`, or `false` if not found.

# Parameters

`value`  
The value to find.

# Return Values

The index of the value, or `false` if not found.

> [!NOTE]
> Values will be compared by value and by type.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::find` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", 1, true]);

var_dump($vector->find("a")); // 0
var_dump($vector->find("b")); // false
var_dump($vector->find("1")); // false
var_dump($vector->find(1));   // 1
?>

   
```

    int(0)
    bool(false)
    bool(false)
    int(1)

       

</div>
