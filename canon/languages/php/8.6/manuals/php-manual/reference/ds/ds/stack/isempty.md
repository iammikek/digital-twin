<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::isEmpty

Returns whether the stack is empty

# Description

    bool Ds\Stack::isEmpty()

Returns whether the stack is empty.

# Parameters

# Return Values

Returns `true` if the stack is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Stack::isEmpty` example

</div>

```
<?php
$a = new \Ds\Stack([1, 2, 3]);
$b = new \Ds\Stack();

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>
