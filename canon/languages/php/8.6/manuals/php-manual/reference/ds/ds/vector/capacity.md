<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/capacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::capacity

Returns the current capacity

# Description

    int Ds\Vector::capacity()

Returns the current capacity.

# Parameters

# Return Values

The current capacity.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::capacity` example

</div>

```
<?php
$vector = new \Ds\Vector();
var_dump($vector->capacity());

$vector->push(...range(1, 50));
var_dump($vector->capacity());

$vector[] = "a";
var_dump($vector->capacity());
?>

   
```

    int(10)
    int(50)
    int(75)

       

</div>
