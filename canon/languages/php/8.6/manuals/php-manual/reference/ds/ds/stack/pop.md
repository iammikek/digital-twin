<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::pop

Removes and returns the value at the top of the stack

# Description

    mixed Ds\Stack::pop()

Removes and returns the value at the top of the stack.

# Parameters

# Return Values

The removed value which was at the top of the stack.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Stack::pop` example

</div>

```
<?php
$stack = new \Ds\Stack();

$stack->push("a");
$stack->push("b");
$stack->push("c");

var_dump($stack->pop());
var_dump($stack->pop());
var_dump($stack->pop());
?>

   
```

    string(1) "c"
    string(1) "b"
    string(1) "a"

       

</div>
