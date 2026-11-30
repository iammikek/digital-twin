<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/sum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::sum

Returns the sum of all values in the vector

# Description

    int Ds\Vector::sum()

Returns the sum of all values in the vector.

> [!NOTE]
> Arrays and objects are considered equal to zero when calculating the sum.

# Parameters

# Return Values

The sum of all the values in the vector as either a `float` or `int` depending on the values in the vector.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::sum` integer example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2, 3]);
var_dump($vector->sum());
?>

   
```

    int(6)

       

</div>

<div class="example">

<div class="title">

`Ds\Vector::sum` float example

</div>

```
<?php
$vector = new \Ds\Vector([1, 2.5, 3]);
var_dump($vector->sum());
?>

   
```

    float(6.5)

       

</div>
