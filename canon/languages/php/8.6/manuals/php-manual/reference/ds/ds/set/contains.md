<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::contains

Determines if the set contains all values

# Description

    bool Ds\Set::contains(mixed $values)

Determines if the set contains all values.

> [!NOTE]
> Values of type `object` are supported. If an object implements `Ds\Hashable`, equality will be determined by the object's `equals` function. If an object does not implement `Ds\Hashable`, objects must be references to the same instance to be considered equal.

> [!CAUTION]
> All comparisons are strict (type and value).

# Parameters

`values`  
Values to check.

# Return Values

`false` if any of the provided `values` are not in the set, `true` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Set::contains` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);

var_dump($set->contains(1));                // true
var_dump($set->contains(1, 2));             // true
var_dump($set->contains(...[1, 2]));        // true

var_dump($set->contains("1"));              // false
var_dump($set->contains(...[1, 2, 3, 4]));  // false

var_dump($set->contains(...[]));            // true
?>

   
```

    bool(true)
    bool(true)
    bool(true)
    bool(false)
    bool(false)
    bool(true)

       

</div>
