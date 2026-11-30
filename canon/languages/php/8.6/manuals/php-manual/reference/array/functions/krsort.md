<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/krsort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

krsort

Sort an array by key in descending order

# Description

    true krsort(array $array, [int $flags = SORT_REGULAR])

Sorts `array` in place by keys in descending order.

# Parameters

`array`  
The input array.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.2.0 | This function now does numeric string comparison under `SORT_REGULAR` using the standard PHP 8 rules. |

# Examples

<div class="example">

<div class="title">

`krsort` example

</div>

```
<?php
$fruits = array("d"=>"lemon", "a"=>"orange", "b"=>"banana", "c"=>"apple");
krsort($fruits);
foreach ($fruits as $key => $val) {
    echo "$key = $val\n";
}
?>

    
```

    d = lemon
    c = apple
    b = banana
    a = orange

        

</div>

# See Also

sort

ksort
