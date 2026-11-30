<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/merge.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::merge

Returns the result of adding all given values to the deque

# Description

    Ds\Deque Ds\Deque::merge(mixed $values)

Returns the result of adding all given values to the deque.

# Parameters

`values`  
A `traversable` object or an `array`.

# Return Values

The result of adding all given values to the deque, effectively the same as adding the values to a copy, then returning that copy.

> [!NOTE]
> The current instance won't be affected.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::merge` example

</div>

```
<?php
$deque = new \Ds\Deque([1, 2, 3]);

var_dump($deque->merge([4, 5, 6]));
var_dump($deque);
?>

   
```

    object(Ds\Deque)#2 (6) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
      [3]=>
      int(4)
      [4]=>
      int(5)
      [5]=>
      int(6)
    }
    object(Ds\Deque)#1 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
