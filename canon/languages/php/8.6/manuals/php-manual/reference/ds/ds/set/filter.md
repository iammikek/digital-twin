<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/filter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::filter

Creates a new set using a

callable

to determine which values to include

# Description

    Ds\Set Ds\Set::filter([callable $callback])

Creates a new set using a `callable` to determine which values to include.

# Parameters

`callback`  
    bool callback(mixed $value)

Optional `callable` which returns `true` if the value should be included, `false` otherwise.

If a callback is not provided, only values which are `true` (see [converting to boolean](#language.types.boolean.casting)) will be included.

# Return Values

A new set containing all the values for which either the `callback` returned `true`, or all values that convert to `true` if a `callback` was not provided.

# Examples

<div class="example">

<div class="title">

`Ds\Set::filter` example using callback function

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3, 4, 5]);

var_dump($set->filter(function($value) {
    return $value % 2 == 0;
}));
?>

   
```

    object(Ds\Set)#3 (2) {
      [0]=>
      int(2)
      [1]=>
      int(4)
    }

       

</div>

<div class="example">

<div class="title">

`Ds\Set::filter` example without a callback function

</div>

```
<?php
$set = new \Ds\Set([0, 1, 'a', true, false]);

var_dump($set->filter());
?>

   
```

    object(Ds\Set)#2 (3) {
      [0]=>
      int(1)
      [1]=>
      string(1) "a"
      [2]=>
      bool(true)
    }

       

</div>
