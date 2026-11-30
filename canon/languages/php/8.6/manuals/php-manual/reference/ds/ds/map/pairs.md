<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/pairs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::pairs

Returns a sequence containing all the pairs of the map

# Description

    Ds\Sequence Ds\Map::pairs()

Returns a `Ds\Sequence` containing all the pairs of the map.

# Parameters

# Return Values

`Ds\Sequence` containing all the pairs of the map.

# Examples

<div class="example">

<div class="title">

`Ds\Map::pairs` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

var_dump($map->pairs());
?>

   
```

    object(Ds\Vector)#8 (3) {
      [0]=>
      object(Ds\Pair)#5 (2) {
        ["key"]=>
        string(1) "a"
        ["value"]=>
        int(1)
      }
      [1]=>
      object(Ds\Pair)#6 (2) {
        ["key"]=>
        string(1) "b"
        ["value"]=>
        int(2)
      }
      [2]=>
      object(Ds\Pair)#7 (2) {
        ["key"]=>
        string(1) "c"
        ["value"]=>
        int(3)
      }
    }

       

</div>
