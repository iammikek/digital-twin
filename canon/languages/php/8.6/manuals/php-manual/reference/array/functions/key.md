<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

key

Fetch a key from an array

# Description

    int key(array $array)

`key` returns the index element of the current array position.

# Parameters

`array`  
The array.

# Return Values

The `key` function simply returns the key of the array element that's currently being pointed to by the internal pointer. It does not move the pointer in any way. If the internal pointer points beyond the end of the elements list or the array is empty, `key` returns `null`.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`key` example

</div>

```
<?php
$array = array(
    'fruit1' => 'apple',
    'fruit2' => 'orange',
    'fruit3' => 'grape',
    'fruit4' => 'apple',
    'fruit5' => 'apple');

// this cycle echoes all associative array
// key where value equals "apple"
while ($fruit_name = current($array)) {
    if ($fruit_name == 'apple') {
        echo key($array), "\n";
    }
    next($array);
}
?>

    
```

    fruit1
    fruit4
    fruit5

        

</div>

# See Also

`current`, `next`, `array_key_first`, [foreach](#control-structures.foreach)
