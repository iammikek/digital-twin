<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/keys.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::keys

Returns a set of the map's keys

# Description

    Ds\Set Ds\Map::keys()

Returns a set containing all the keys of the map, in the same order.

# Parameters

# Return Values

A `Ds\Set` containing all the keys of the map.

# Examples

<div class="example">

<div class="title">

`Ds\Map::keys` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
var_dump($map->keys());
?>

   
```

    object(Ds\Set)#2 (3) {
      [0]=>
      string(1) "a"
      [1]=>
      string(1) "b"
      [2]=>
      string(1) "c"
    }

       

</div>
