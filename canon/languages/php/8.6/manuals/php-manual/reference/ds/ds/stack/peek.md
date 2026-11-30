<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/peek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::peek

Returns the value at the top of the stack

# Description

    mixed Ds\Stack::peek()

Returns the value at the top of the stack, but does not remove it.

# Parameters

# Return Values

The value at the top of the stack.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Stack::peek` example

</div>

```
<?php
$stack = new \Ds\Stack();

$stack->push("a");
$stack->push("b");
$stack->push("c");

var_dump($stack->peek());
?>

   
```

    string(1) "c"

       

</div>
