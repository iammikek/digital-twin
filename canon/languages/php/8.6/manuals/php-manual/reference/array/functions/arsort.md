<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/arsort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

arsort

Sort an array in descending order and maintain index association

# Description

    true arsort(array $array, [int $flags = SORT_REGULAR])

Sorts `array` in place in descending order, such that its keys maintain their correlation with the values they are associated with.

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

`arsort` example

</div>

```
<?php
$fruits = array("d" => "lemon", "a" => "orange", "b" => "banana", "c" => "apple");
arsort($fruits);
foreach ($fruits as $key => $val) {
    echo "$key = $val\n";
}
?>

    
```

    a = orange
    d = lemon
    b = banana
    c = apple

        

The fruits have been sorted in reverse alphabetical order, and the index associated with each element has been maintained.

</div>

# See Also

sort

asort
