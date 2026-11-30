<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/slice.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::slice

Returns a subset of the map defined by a starting index and length

# Description

    Ds\Map Ds\Map::slice(int $index, [int $length])

Returns a subset of the map defined by a starting `index` and `length`.

# Parameters

`index`  
The index at which the range starts.

If positive, the range will start at that index in the map. If negative, the range will start that far from the end.

`length`  
If a length is given and is positive, the resulting map will have up to that many pairs in it. If a length is given and is negative, the range will stop that many pairs from the end. If the length results in an overflow, only pairs up to the end of the map will be included. If a length is not provided, the resulting map will contain all pairs between the index and the end of the map.

# Return Values

A subset of the map defined by a starting index and length.

# Examples

<div class="example">

<div class="title">

`Ds\Map::slice` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3, "d" => 4, "e" => 5]);

// Slice from 2 onwards
print_r($map->slice(2)->toArray());

// Slice from 1, for a length of 3
print_r($map->slice(1, 3)->toArray());

// Slice from 1 onwards
print_r($map->slice(1)->toArray());

// Slice from 2 from the end onwards
print_r($map->slice(-2)->toArray());

// Slice from 1 to 1 from the end
print_r($map->slice(1, -1)->toArray());
?>

   
```

    Array
    (
        [c] => 3
        [d] => 4
        [e] => 5
    )
    Array
    (
        [b] => 2
        [c] => 3
        [d] => 4
    )
    Array
    (
        [b] => 2
        [c] => 3
        [d] => 4
        [e] => 5
    )
    Array
    (
        [d] => 4
        [e] => 5
    )
    Array
    (
        [b] => 2
        [c] => 3
        [d] => 4
    )

       

</div>
