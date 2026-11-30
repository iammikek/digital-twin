<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/map.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::map

Returns the result of applying a callback to each value

# Description

    Ds\Set Ds\Set::map(callable $callback)

Returns the result of applying a `callback` function to each value in the set.

# Parameters

`callback`  
The callback to apply to each value in the set must have the following signature:

    mixed callback(mixed $value)

# Return Values

Returns a new `Ds\Set` instance where each value is the result of applying the `callback` to each value of the set.

# Examples

<div class="example">

<div class="title">

Ds\Set::map example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);

var_dump($set->map(function($value) { return $value * 2; }));
var_dump($set);
?>

   
```

    object(Ds\Set)#3 (3) {
      [0]=>
      int(2)
      [1]=>
      int(4)
      [2]=>
      int(6)
    }
    object(Ds\Set)#1 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
