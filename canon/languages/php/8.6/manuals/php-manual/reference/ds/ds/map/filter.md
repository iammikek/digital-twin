<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/filter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::filter

Creates a new map using a

callable

to determine which pairs to include

# Description

    Ds\Map Ds\Map::filter([callable $callback])

Creates a new map using a `callable` to determine which pairs to include.

# Parameters

`callback`  
    bool callback(mixed $key, mixed $value)

Optional `callable` which returns `true` if the pair should be included, `false` otherwise.

If a callback is not provided, only values which are `true` (see [converting to boolean](#language.types.boolean.casting)) will be included.

# Return Values

A new map containing all the pairs for which either the `callback` returned `true`, or all values that convert to `true` if a `callback` was not provided.

# Examples

<div class="example">

<div class="title">

`Ds\Map::filter` example using callback function

</div>

```
<?php
$map = new \Ds\Map(["a", "b", "c", "d", "e"]);

var_dump($map->filter(function($key, $value) {
    return $key % 2 == 0;
}));
?>

   
```

    object(Ds\Map)#3 (3) {
      [0]=>
      object(Ds\Pair)#2 (2) {
        ["key"]=>
        int(0)
        ["value"]=>
        string(1) "a"
      }
      [1]=>
      object(Ds\Pair)#4 (2) {
        ["key"]=>
        int(2)
        ["value"]=>
        string(1) "c"
      }
      [2]=>
      object(Ds\Pair)#5 (2) {
        ["key"]=>
        int(4)
        ["value"]=>
        string(1) "e"
      }
    }

       

</div>

<div class="example">

<div class="title">

`Ds\Map::filter` example without a callback function

</div>

```
<?php
$map = new \Ds\Map(["a" => 0, "b" => 1, "c" => true, "d" => false]);

var_dump($map->filter());
?>

   
```

    object(Ds\Map)#2 (3) {
      [0]=>
      int(1)
      [1]=>
      string(1) "a"
      [2]=>
      bool(true)
    }

       

</div>
