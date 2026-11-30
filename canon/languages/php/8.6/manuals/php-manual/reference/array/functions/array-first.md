<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/array-first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

array_first

Gets the first value of an array

# Description

    mixed array_first(array $array)

Get the first value of the given `array`.

# Parameters

`array`  
An array.

# Return Values

Returns the first value of `array` if the array is not empty; `null` otherwise.

# Examples

<div id="array_first.example.basic" class="example">

<div class="title">

Basic `array_first` Usage

</div>

```
<?php
$array = [1 => 'a', 0 => 'b', 3 => 'c', 2 => 'd'];

$firstValue = array_first($array);

var_dump($firstValue);
?>

   
```

    string(1) "a"

       

</div>

# See Also

array_key_first

array_last
