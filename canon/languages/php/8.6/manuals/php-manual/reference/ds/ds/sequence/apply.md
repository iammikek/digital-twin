<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/apply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::apply

Updates all values by applying a callback function to each value

# Description

    void Ds\Sequence::apply(callable $callback)

Updates all values by applying a `callback` function to each value in the sequence.

# Parameters

`callback`  
    mixed callback(mixed $value)

A `callable` to apply to each value in the sequence.

The callback should return what the value should be replaced by.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::apply` example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2, 3]);
$sequence->apply(function($value) { return $value * 2; });

print_r($sequence);
?>

   
```

    Ds\Vector Object
    (
        [0] => 2
        [1] => 4
        [2] => 6
    )

       

</div>
