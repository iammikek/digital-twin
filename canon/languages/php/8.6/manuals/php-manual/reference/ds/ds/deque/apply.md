<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/apply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::apply

Updates all values by applying a callback function to each value

# Description

    void Ds\Deque::apply(callable $callback)

Updates all values by applying a `callback` function to each value in the deque.

# Parameters

`callback`  
    mixed callback(mixed $value)

A `callable` to apply to each value in the deque.

The callback should return what the value should be replaced by.

# Return Values

# Examples

<div class="example">

<div class="title">

`Ds\Deque::apply` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);
$deque->apply(function($value) { return $value * 2; });

print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => 2
        [1] => 4
        [2] => 6
    )

       

</div>
