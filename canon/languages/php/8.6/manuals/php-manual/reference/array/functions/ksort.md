<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/ksort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ksort

Sort an array by key in ascending order

# Description

    true ksort(array $array, [int $flags = SORT_REGULAR])

Sorts `array` in place by keys in ascending order.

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

`ksort` example

</div>

```
<?php
$fruits = array("d"=>"lemon", "a"=>"orange", "b"=>"banana", "c"=>"apple");
ksort($fruits);
foreach ($fruits as $key => $val) {
    echo "$key = $val\n";
}
?>

    
```

    a = orange
    b = banana
    c = apple
    d = lemon

        

</div>

<div class="example">

<div class="title">

`ksort` with `int` keys

</div>

```
<?php
$a = [0 => 'First', 2 => 'Last', 1 => 'Middle'];
var_dump($a);
ksort($a);
var_dump($a);
?>

    
```

    array(3) {
      [0]=>
      string(5) "First"
      [2]=>
      string(4) "Last"
      [1]=>
      string(6) "Middle"
    }
    array(3) {
      [0]=>
      string(5) "First"
      [1]=>
      string(6) "Middle"
      [2]=>
      string(4) "Last"
    }

        

</div>

# See Also

sort

krsort
