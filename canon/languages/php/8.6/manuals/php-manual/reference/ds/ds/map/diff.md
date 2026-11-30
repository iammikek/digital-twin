<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/diff.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::diff

Creates a new map using keys that aren't in another map

# Description

    Ds\Map Ds\Map::diff(Ds\Map $map)

Returns the result of removing all keys from the current instance that are present in a given `map`.

`A \ B = {x ∈ A | x ∉ B}`

# Parameters

`map`  
The map containing the keys to exclude in the resulting map.

# Return Values

The result of removing all keys from the current instance that are present in a given `map`.

# See Also

[Complement](https://en.wikipedia.org/wiki/Complement_(set_theory)) on Wikipedia

# Examples

<div class="example">

<div class="title">

`Ds\Map::diff` example

</div>

```
<?php
$a = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
$b = new \Ds\Map(["b" => 4, "c" => 5, "d" => 6]);

var_dump($a->diff($b));
?>

   
```

    object(Ds\Map)#3 (1) {
      [0]=>
      object(Ds\Pair)#4 (2) {
        ["key"]=>
        string(1) "a"
        ["value"]=>
        int(1)
      }
    }

       

</div>
