<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::last

Returns the last value

# Description

    mixed Ds\Vector::last()

Returns the last value in the vector.

# Parameters

# Return Values

The last value in the vector.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::last` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);
var_dump($vector->last());
?>

   
```

    int(3)

       

</div>
