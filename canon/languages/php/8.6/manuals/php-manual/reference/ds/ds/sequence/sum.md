<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/sum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::sum

Returns the sum of all values in the sequence

# Description

    int Ds\Sequence::sum()

Returns the sum of all values in the sequence.

> [!NOTE]
> Arrays and objects are considered equal to zero when calculating the sum.

# Parameters

# Return Values

The sum of all the values in the sequence as either a `float` or `int` depending on the values in the sequence.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::sum` integer example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2, 3]);
var_dump($sequence->sum());
?>

   
```

    int(6)

       

</div>

<div class="example">

<div class="title">

`Ds\Sequence::sum` float example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2.5, 3]);
var_dump($sequence->sum());
?>

   
```

    float(6.5)

       

</div>
