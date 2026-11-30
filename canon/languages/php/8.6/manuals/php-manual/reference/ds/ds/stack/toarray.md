<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::toArray

Converts the stack to an

array

# Description

    array Ds\Stack::toArray()

Converts the stack to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the stack.

# Examples

<div class="example">

<div class="title">

`Ds\Stack::toArray` example

</div>

```
<?php
$stack = new \Ds\Stack([1, 2, 3]);

var_dump($stack->toArray());
?>

   
```

    array(3) {
      [0]=>
      int(3)
      [1]=>
      int(2)
      [2]=>
      int(1)
    }

       

</div>
