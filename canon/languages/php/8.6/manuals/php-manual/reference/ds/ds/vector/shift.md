<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/shift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::shift

Removes and returns the first value

# Description

    mixed Ds\Vector::shift()

Removes and returns the first value.

# Parameters

# Return Values

The first value, which was removed.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::shift` example

</div>

```
<?php
$vector = new \Ds\Vector(["a", "b", "c"]);

var_dump($vector->shift());
var_dump($vector->shift());
var_dump($vector->shift());
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>
