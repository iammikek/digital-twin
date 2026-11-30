<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::first

Returns the first value in the vector

# Description

    mixed Ds\Vector::first()

Returns the first value in the vector.

# Parameters

# Return Values

The first value in the vector.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::first` example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);
var_dump($vector->first());
?>

   
```

    int(1)

       

</div>
