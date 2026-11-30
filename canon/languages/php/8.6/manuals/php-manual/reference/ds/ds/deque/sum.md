<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/sum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::sum

Returns the sum of all values in the deque

# Description

    int Ds\Deque::sum()

Returns the sum of all values in the deque.

> [!NOTE]
> Arrays and objects are considered equal to zero when calculating the sum.

# Parameters

# Return Values

The sum of all the values in the deque as either a `float` or `int` depending on the values in the deque.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::sum` integer example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);
var_dump($deque->sum());
?>

   
```

    int(6)

       

</div>

<div class="example">

<div class="title">

`Ds\Deque::sum` float example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2.5, 3]);
var_dump($deque->sum());
?>

   
```

    float(6.5)

       

</div>
