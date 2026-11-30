<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayobject/asort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayObject::asort

Sort the entries by value

# Description

    true ArrayObject::asort([int $flags = SORT_REGULAR])

Sorts the entries in ascending order, such that its keys maintain their correlation with the values they are associated with.

This is used mainly when sorting associative arrays where the actual element order is significant.

# Parameters

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ArrayObject::asort` example

</div>

```
<?php
$fruits = array("d" => "lemon", "a" => "orange", "b" => "banana", "c" => "apple");
$fruitArrayObject = new ArrayObject($fruits);
$fruitArrayObject->asort();

foreach ($fruitArrayObject as $key => $val) {
    echo "$key = $val\n";
}
?>

    
```

    c = apple
    b = banana
    d = lemon
    a = orange

        

The fruits have been sorted in alphabetical order, and the key associated with each entry has been maintained.

</div>

# See Also

ArrayObject::ksort, ArrayObject::natsort, ArrayObject::natcasesort, ArrayObject::uasort, ArrayObject::uksort, `asort`
