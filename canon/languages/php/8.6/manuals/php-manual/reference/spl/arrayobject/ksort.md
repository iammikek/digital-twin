<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/ksort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::ksort

Sort the entries by key

# Description

    true ArrayObject::ksort([int $flags = SORT_REGULAR])

Sorts the entries by key, maintaining key to entry correlations. This is useful mainly for associative arrays.

# Parameters

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ArrayObject::ksort` example

</div>

```
<?php
$fruits = array("d" => "lemon", "a" => "orange", "b" => "banana", "c" => "apple");
$fruitArrayObject = new ArrayObject($fruits);
$fruitArrayObject->ksort();

foreach ($fruitArrayObject as $key => $val) {
    echo "$key = $val\n";
}
 ?>

    
```

    a = orange
    b = banana
    c = apple
    d = lemon

        

</div>

# See Also

ArrayObject::asort, ArrayObject::natsort, ArrayObject::natcasesort, ArrayObject::uasort, ArrayObject::uksort, `ksort`
