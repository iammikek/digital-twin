<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/hasvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::hasValue

Determines whether the map contains a given value

# Description

    bool Ds\Map::hasValue(mixed $value)

Determines whether the map contains a given value.

# Parameters

`value`  
The value to look for.

# Return Values

Returns `true` if the value could be found, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Map::hasValue` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

var_dump($map->hasValue(1)); // true
var_dump($map->hasValue(4)); // false
?>

   
```

    bool(true)
    bool(false)

       

</div>
