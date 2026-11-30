<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::clear

Removes all values

# Description

    void Ds\Vector::clear()

Removes all values from the vector.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Vector::clear` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);
print_r($vector);

$vector->clear();
print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Vector Object
    (
    )

       

</div>
