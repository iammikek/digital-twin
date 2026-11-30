<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/rsort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rsort

Sort an array in descending order

# Description

    true rsort(array $array, [int $flags = SORT_REGULAR])

Sorts `array` in place by values in descending order.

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

`rsort` example

</div>

```
<?php
$fruits = array("lemon", "orange", "banana", "apple");
rsort($fruits);
foreach ($fruits as $key => $val) {
    echo "$key = $val\n";
}
?>

    
```

    0 = orange
    1 = lemon
    2 = banana
    3 = apple

        

The fruits have been sorted in reverse alphabetical order.

</div>

# See Also

sort

arsort

krsort
