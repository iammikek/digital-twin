<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/capacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::capacity

Returns the current capacity

# Description

    int Ds\Set::capacity()

Returns the current capacity.

# Parameters

# Return Values

The current capacity.

# Examples

<div class="example">

<div class="title">

`Ds\Set::capacity` example

</div>

```
<?php
$set = new \Ds\Set();
var_dump($set->capacity());

$set->add(...range(1, 50));
var_dump($set->capacity());
?>

   
```

    int(16)
    int(64)

       

</div>
