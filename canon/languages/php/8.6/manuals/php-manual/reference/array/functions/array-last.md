<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_last

Gets the last value of an array

# Description

    mixed array_last(array $array)

Get the last value of the given `array`.

# Parameters

`array`  
An array.

# Return Values

Returns the last value of `array` if the array is not empty; `null` otherwise.

# Examples

<div id="array_last.example.basic" class="example">

<div class="title">

Basic `array_last` Usage

</div>

```
<?php
$array = [1 => 'a', 0 => 'b', 3 => 'c', 2 => 'd'];

$lastValue = array_last($array);

var_dump($lastValue);
?>

   
```

    string(1) "d"

       

</div>

# See Also

array_key_last

array_first
