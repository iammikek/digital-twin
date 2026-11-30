<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/map.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::map

Returns the result of applying a callback to each value

# Description

    Ds\Deque Ds\Deque::map(callable $callback)

Returns the result of applying a `callback` function to each value in the deque.

# Parameters

`callback`  
    mixed callback(mixed $value)

A `callable` to apply to each value in the deque.

The callable should return what the new value will be in the new deque.

# Return Values

The result of applying a `callback` to each value in the deque.

> [!NOTE]
> The values of the current instance won't be affected.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::map` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);

print_r($deque->map(function($value) { return $value * 2; }));
print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => 2
        [1] => 4
        [2] => 6
    )
    Ds\Deque Object
    (
        [0] => 1
        [1] => 2
        [2] => 3
    )

       

</div>
