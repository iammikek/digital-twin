<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::toArray

Converts the map to an

array

# Description

    array Ds\Map::toArray()

Converts the map to an `array`.

> [!CAUTION]
> Maps with non-scalar keys can't be converted to an `array`.

> [!CAUTION]
> An `array` will treat all numeric keys as integers, eg. `"1"` and `1` as keys in the map will only result in `1` being included in the array.

> [!NOTE]
> Casting to an `array` is not supported yet.

# Parameters

# Return Values

An `array` containing all the values in the same order as the map.

# Examples

<div class="example">

<div class="title">

`Ds\Map::toArray` example

</div>

```
<?php
$map = new \Ds\Map([
    "a" => 1,
    "b" => 2,
    "c" => 3,
]);

var_dump($map->toArray());
?>

   
```

    array(3) {
      ["a"]=>
      int(1)
      ["b"]=>
      int(2)
      ["c"]=>
      int(3)
    }

       

</div>
