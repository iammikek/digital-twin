<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::isEmpty

Returns whether the map is empty

# Description

    bool Ds\Map::isEmpty()

Returns whether the map is empty.

# Parameters

# Return Values

Returns `true` if the map is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Map::isEmpty` example

</div>

```
<?php
$a = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
$b = new \Ds\Map();

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>
