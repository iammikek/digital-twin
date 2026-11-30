<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/sum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::sum

Returns the sum of all values in the set

# Description

    int Ds\Set::sum()

Returns the sum of all values in the set.

> [!NOTE]
> Arrays and objects are considered equal to zero when calculating the sum.

# Parameters

# Return Values

The sum of all the values in the set as either a `float` or `int` depending on the values in the set.

# Examples

<div class="example">

<div class="title">

`Ds\Set::sum` integer example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);
var_dump($set->sum());
?>

   
```

    int(6)

       

</div>

<div class="example">

<div class="title">

`Ds\Set::sum` float example

</div>

```
<?php
$set = new \Ds\Set([1, 2.5, 3]);
var_dump($set->sum());
?>

   
```

    float(6.5)

       

</div>
