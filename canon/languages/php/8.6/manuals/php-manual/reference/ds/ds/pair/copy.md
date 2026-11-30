<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/pair/copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Pair::copy

Returns a shallow copy of the pair

# Description

    Ds\Pair Ds\Pair::copy()

Returns a shallow copy of the pair.

# Parameters

# Return Values

Returns a shallow copy of the pair.

# Examples

<div class="example">

<div class="title">

`Ds\Pair::copy` example

</div>

```
<?php
$a = new \Ds\Pair("a", 1);
$b = $a->copy();

$a->key = "x";

print_r($a);
print_r($b);
?>

   
```

    Ds\Pair Object
    (
        [key] => x
        [value] => 1
    )
    Ds\Pair Object
    (
        [key] => a
        [value] => 1
    )

       

</div>
