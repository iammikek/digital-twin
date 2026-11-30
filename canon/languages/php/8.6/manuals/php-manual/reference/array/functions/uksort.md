<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/uksort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uksort

Sort an array by keys using a user-defined comparison function

# Description

    true uksort(array $array, callable $callback)

Sorts `array` in place by keys using a user-supplied comparison function to determine the order.

# Parameters

`array`  
The input array.

`callback`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`uksort` example

</div>

```
<?php
function cmp($a, $b)
{
    $a = preg_replace('@^(a|an|the) @', '', $a);
    $b = preg_replace('@^(a|an|the) @', '', $b);
    return strcasecmp($a, $b);
}

$a = array("John" => 1, "the Earth" => 2, "an apple" => 3, "a banana" => 4);

uksort($a, "cmp");

foreach ($a as $key => $value) {
    echo "$key: $value\n";
}
?>

    
```

    an apple: 3
    a banana: 4
    the Earth: 2
    John: 1

        

</div>

# See Also

usort

uasort
