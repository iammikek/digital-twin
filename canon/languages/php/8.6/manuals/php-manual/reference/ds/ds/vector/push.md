<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/push.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::push

Adds values to the end of the vector

# Description

    void Ds\Vector::push(mixed $values)

Adds values to the end of the vector.

# Parameters

`values`  
The values to add.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Vector::push` example

</div>

```
<?php
$vector = new \Ds\Vector();

$vector->push("a");
$vector->push("b");
$vector->push("c", "d");
$vector->push(...["e", "f"]);

print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => a
        [1] => b
        [2] => c
        [3] => d
        [4] => e
        [5] => f
    )

       

</div>
