<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/skip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::skip

Returns the pair at a given positional index

# Description

    Ds\Pair Ds\Map::skip(int $position)

Returns the pair at a given zero-based `position`.

# Parameters

`position`  
The zero-based positional index to return.

# Return Values

Returns the `Ds\Pair` at the given `position`.

# Errors/Exceptions

`OutOfRangeException` if the position is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Map::skip` example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

var_dump($map->skip(1));
?>

   
```

    object(Ds\Pair)#2 (2) {
      ["key"]=>
      string(1) "b"
      ["value"]=>
      int(2)
    }

       

</div>
