<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::toArray

Converts the deque to an

array

# Description

    array Ds\Deque::toArray()

Converts the deque to an `array`.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the deque.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::toArray` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);

var_dump($deque->toArray());
?>

   
```

    array(3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
