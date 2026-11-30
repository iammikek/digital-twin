<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/asort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

asort

Sort an array in ascending order and maintain index association

# Description

    true asort(array $array, [int $flags = SORT_REGULAR])

Sorts `array` in place in ascending order, such that its keys maintain their correlation with the values they are associated with.

This is used mainly when sorting associative arrays where the actual element order is significant.

# Parameters

`array`  
The input array.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`asort` example

</div>

```
<?php
$fruits = array("d" => "lemon", "a" => "orange", "b" => "banana", "c" => "apple");
asort($fruits);
foreach ($fruits as $key => $val) {
    echo "$key = $val\n";
}
?>

    
```

    c = apple
    b = banana
    d = lemon
    a = orange

        

The fruits have been sorted in alphabetical order, and the index associated with each element has been maintained.

</div>

# See Also

sort

arsort
