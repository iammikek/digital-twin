<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/capacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::capacity

Returns the current capacity

# Description

    int Ds\Deque::capacity()

Returns the current capacity.

# Parameters

# Return Values

The current capacity.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::capacity` example

</div>

```
<?php
$deque = new \Ds\Deque();
var_dump($deque->capacity());

$deque->push(...range(1, 50));
var_dump($deque->capacity());
?>

   
```

    int(8)
    int(64)

       

</div>
