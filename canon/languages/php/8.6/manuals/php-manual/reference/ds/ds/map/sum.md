<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/sum.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::sum

Returns the sum of all values in the map

# Description

    int Ds\Map::sum()

Returns the sum of all values in the map.

> [!NOTE]
> Arrays and objects are considered equal to zero when calculating the sum.

# Parameters

# Return Values

The sum of all the values in the map as either a `float` or `int` depending on the values in the map.

# Examples

<div class="example">

<div class="title">

`Ds\Map::sum` integer example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);
var_dump($map->sum());
?>

   
```

    int(6)

       

</div>

<div class="example">

<div class="title">

`Ds\Map::sum` float example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2.5, "c" => 3]);
var_dump($map->sum());
?>

   
```

    float(6.5)

       

</div>
