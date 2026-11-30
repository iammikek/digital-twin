<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sort

Sort an array in ascending order

# Description

    true sort(array $array, [int $flags = SORT_REGULAR])

Sorts `array` in place by values in ascending order.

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

`sort` example

</div>

```
<?php

$fruits = array("lemon", "orange", "banana", "apple");
sort($fruits);
foreach ($fruits as $key => $val) {
    echo "fruits[" . $key . "] = " . $val . "\n";
}

?>

    
```

    fruits[0] = apple
    fruits[1] = banana
    fruits[2] = lemon
    fruits[3] = orange

        

</div>

The fruits have been sorted in alphabetical order.

<div class="example">

<div class="title">

`sort` example using case-insensitive natural ordering

</div>

```
<?php

$fruits = array(
    "Orange1", "orange2", "Orange3", "orange20"
);
sort($fruits, SORT_NATURAL | SORT_FLAG_CASE);
foreach ($fruits as $key => $val) {
    echo "fruits[" . $key . "] = " . $val . "\n";
}

?>

    
```

    fruits[0] = Orange1
    fruits[1] = orange2
    fruits[2] = Orange3
    fruits[3] = orange20

        

</div>

The fruits have been sorted like `natcasesort`.

# Notes

> [!NOTE]
> Like most PHP sorting functions, `sort` uses an implementation of [Quicksort](https://en.wikipedia.org/wiki/Quicksort). The pivot is chosen in the middle of the partition resulting in an optimal time for already sorted arrays. This is however an implementation detail you shouldn't rely on.

> [!WARNING]
> Be careful when sorting arrays with mixed types values because `sort` can produce unexpected results, if `flags` is `SORT_REGULAR`.

# See Also

rsort
