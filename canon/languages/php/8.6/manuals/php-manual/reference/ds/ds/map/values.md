<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/values.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::values

Returns a sequence of the map's values

# Description

    Ds\Sequence Ds\Map::values()

Returns a sequence containing all the values of the map, in the same order.

# Parameters

# Return Values

A `Ds\Sequence` containing all the values of the map.

# Examples

<div class="example">

<div class="title">

`Ds\Map::values` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
var_dump($map->values());
?>

   
```

    object(Ds\Vector)#2 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
