<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::get

Returns the value at a given index

# Description

    mixed Ds\Vector::get(int $index)

Returns the value at a given index.

# Parameters

`index`  
The index to access, starting at 0.

# Return Values

The value at the requested index.

# Errors/Exceptions

`OutOfRangeException` if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::get` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

var_dump($vector->get(0));
var_dump($vector->get(1));
var_dump($vector->get(2));
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

<div class="example">

<div class="title">

`Ds\Vector::get` example using array syntax

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

var_dump($vector[0]);
var_dump($vector[1]);
var_dump($vector[2]);
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>
