<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::isEmpty

Returns whether the deque is empty

# Description

    bool Ds\Deque::isEmpty()

Returns whether the deque is empty.

# Parameters

# Return Values

Returns `true` if the deque is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::isEmpty` example

</div>

```
<?php
$a = new \Ds\Deque([1, 2, 3]);
$b = new \Ds\Deque();

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>
