<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/find.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::find

Attempts to find a value's index

# Description

    mixed Ds\Deque::find(mixed $value)

Returns the index of the `value`, or `false` if not found.

# Parameters

`value`  
The value to find.

# Return Values

The index of the value, or `false` if not found.

> [!NOTE]
> Values will be compared by value and by type.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::find` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", 1, true]);

var_dump($deque->find("a")); // 0
var_dump($deque->find("b")); // false
var_dump($deque->find("1")); // false
var_dump($deque->find(1));   // 1
?>

   
```

    int(0)
    bool(false)
    bool(false)
    int(1)

       

</div>
