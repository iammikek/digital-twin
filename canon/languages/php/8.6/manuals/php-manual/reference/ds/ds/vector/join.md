<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/join.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::join

Joins all values together as a string

# Description

    string Ds\Vector::join([string $glue])

Joins all values together as a string using an optional separator between each value.

# Parameters

`glue`  
An optional string to separate each value.

# Return Values

All values of the vector joined together as a string.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::join` example using a separator string

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c", 1, 2, 3]);

var_dump($vector->join("|"));
?>

   
```

    string(11) "a|b|c|1|2|3"

       

</div>

<div class="example">

<div class="title">

`Ds\Vector::join` example without a separator string

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c", 1, 2, 3]);

var_dump($vector->join());
?>

   
```

    string(6) "abc123"

       

</div>
