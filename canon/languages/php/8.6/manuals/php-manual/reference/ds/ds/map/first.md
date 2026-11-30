<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::first

Returns the first pair in the map

# Description

    Ds\Pair Ds\Map::first()

Returns the first pair in the map.

# Parameters

# Return Values

The first pair in the map.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Map::first` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
var_dump($map->first());
?>

   
```

    object(Ds\Pair)#2 (2) {
      ["key"]=>
      string(1) "a"
      ["value"]=>
      int(1)
    }

       

</div>
