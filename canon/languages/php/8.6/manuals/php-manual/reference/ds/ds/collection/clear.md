<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/collection/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Collection::clear

Removes all values

# Description

    void Ds\Collection::clear()

Removes all values from the collection.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Collection::clear` example

</div>

```
<?php
$collection = new \Ds\Vector([1, 2, 3]);
print_r($collection);

$collection->clear();
print_r($collection);
?>

   
```

    Ds\Vector Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )
    Ds\Vector Object
    (
    )

       

</div>
