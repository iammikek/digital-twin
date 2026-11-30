<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::set

Updates a value at a given index

# Description

    void Ds\Vector::set(int $index, mixed $value)

Updates a value at a given index.

# Parameters

`index`  
The index of the value to update.

`value`  
The new value.

# Return Values

# Errors/Exceptions

`OutOfRangeException` if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::set` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

$vector->set(1, "_");
print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => a
        [1] => _
        [2] => c
    )

       

</div>

<div class="example">

<div class="title">

`Ds\Vector::set` example using array syntax

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

$vector[1] = "_";
print_r($vector);
?>

   
```

    Ds\Vector Object
    (
        [0] => a
        [1] => _
        [2] => c
    )

       

</div>
