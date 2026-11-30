<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::contains

Determines if the vector contains given values

# Description

    bool Ds\Vector::contains(mixed $values)

Determines if the vector contains all values.

# Parameters

`values`  
Values to check.

# Return Values

`false` if any of the provided `values` are not in the vector, `true` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::contains` example

</div>

```
<?php
$vector = new \Ds\Vector(['a', 'b', 'c', 1, 2, 3]);

var_dump($vector->contains('a'));                // true
var_dump($vector->contains('a', 'b'));           // true
var_dump($vector->contains('c', 'd'));           // false

var_dump($vector->contains(...['c', 'b', 'a'])); // true

// Always strict
var_dump($vector->contains(1));                  // true
var_dump($vector->contains('1'));                // false

var_dump($vector->contains(...[]));                // true
?>

   
```

    bool(true)
    bool(true)
    bool(false)
    bool(true)
    bool(true)
    bool(false)
    bool(true)

       

</div>
