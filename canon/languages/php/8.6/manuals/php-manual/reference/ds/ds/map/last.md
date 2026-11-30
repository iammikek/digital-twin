<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::last

Returns the last pair of the map

# Description

    Ds\Pair Ds\Map::last()

Returns the last pair of the map.

# Parameters

# Return Values

The last pair of the map.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Map::last` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
var_dump($map->last());
?>

   
```

    object(Ds\Pair)#2 (2) {
      ["key"]=>
      string(1) "c"
      ["value"]=>
      int(3)
    }

       

</div>
