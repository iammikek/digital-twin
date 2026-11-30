<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::pop

Removes and returns the last value

# Description

    mixed Ds\Vector::pop()

Removes and returns the last value.

# Parameters

# Return Values

The removed last value.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::pop` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);

var_dump($vector->pop());
var_dump($vector->pop());
var_dump($vector->pop());
?>

   
```

    int(3)
    int(2)
    int(1)

       

</div>
