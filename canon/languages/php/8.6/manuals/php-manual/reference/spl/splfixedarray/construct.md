<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfixedarray/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFixedArray::\_\_construct

Constructs a new fixed array

# Description

<div data-wrapper="1" role="SplFixedArray">

public

</div>

<div data-wrapper="1" role="SplFixedArray">

SplFixedArray::\_\_construct

</div>

<div data-wrapper="1" role="SplFixedArray">

int

</div>

<div data-wrapper="1" role="SplFixedArray">

size

</div>

<div data-wrapper="1" role="SplFixedArray">

0

</div>

Initializes a fixed array with a number of `null` values equal to `size`.

# Parameters

`size`  
The size of the fixed array. This expects a number between `0` and `PHP_INT_MAX`.

# Errors/Exceptions

Throws a `ValueError` when `size` is a negative integer.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a `ValueError` if `size` is a negative; previously it threw a `InvalidArgumentException`. |

# Examples

<div class="example">

<div class="title">

`SplFixedArray::__construct` example

</div>

```
<?php
$array = new SplFixedArray(5);

$array[1] = 2;
$array[4] = "foo";

foreach($array as $v) {
  var_dump($v);
}
?>

    
```

    NULL
    int(2)
    NULL
    NULL
    string(3) "foo"

        

</div>
