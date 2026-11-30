<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/haskey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::hasKey

Determines whether the map contains a given key

# Description

    bool Ds\Map::hasKey(mixed $key)

Determines whether the map contains a given key.

# Parameters

`key`  
The key to look for.

# Return Values

Returns `true` if the key could be found, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Map::hasKey` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

var_dump($map->hasKey("a")); // true
var_dump($map->hasKey("e")); // false
?>

   
```

    bool(true)
    bool(false)

       

</div>
