<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/map/reduce.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Map::reduce

Reduces the map to a single value using a callback function

# Description

    mixed Ds\Map::reduce(callable $callback, [mixed $initial])

Reduces the map to a single value using a callback function.

# Parameters

`callback`  
    mixed callback(mixed $carry, mixed $key, mixed $value)

`carry`  
The return value of the previous callback, or `initial` if it's the first iteration.

`key`  
The key of the current iteration.

`value`  
The value of the current iteration.

`initial`  
The initial value of the carry value. Can be `null`.

# Return Values

The return value of the final callback.

# Examples

<div class="example">

<div class="title">

`Ds\Map::reduce` with initial value example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

$callback = function($carry, $key, $value) {
    return $carry * $value;
};

var_dump($map->reduce($callback, 5));

// Iterations:
//
// $carry = $initial = 5
//
// $carry = $carry * 1 =  5
// $carry = $carry * 2 = 10
// $carry = $carry * 3 = 30
?>

   
```

    int(30)

       

</div>

<div class="example">

<div class="title">

`Ds\Map::reduce` without an initial value example

</div>

```
<?php
$map = new \Ds\Map(["a" => 1, "b" => 2, "c" => 3]);

var_dump($map->reduce(function($carry, $key, $value) {
    return $carry + $value + 5;
}));

// Iterations:
//
// $carry = $initial = null
//
// $carry = $carry + 1 + 5 =  6
// $carry = $carry + 2 + 5 = 13
// $carry = $carry + 3 + 5 = 21
?>

   
```

    int(21)

       

</div>
