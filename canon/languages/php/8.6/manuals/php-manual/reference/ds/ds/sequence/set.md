<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::set

Updates a value at a given index

# Description

    void Ds\Sequence::set(int $index, mixed $value)

Updates a value at a given index.

# Parameters

`index`  
The index of the value to update.

`value`  
The new value.

# Return Values

# Errors/Exceptions

OutOfRangeException if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::set` example

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);

$sequence->set(1, "_");
print_r($sequence);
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

`Ds\Sequence::set` example using array syntax

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);

$sequence[1] = "_";
print_r($sequence);
?>

   
```

    Ds\Vector Object
    (
        [0] => a
        [1] => _
        [2] => c
    )

       

</div>
