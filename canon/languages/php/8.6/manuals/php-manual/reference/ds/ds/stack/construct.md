<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/stack/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Stack::\_\_construct

Creates a new instance

# Description

public

Ds\Stack::\_\_construct

mixed

values

Creates a new instance, using either a `traversable` object or an `array` for the initial `values`.

# Parameters

`values`  
A traversable object or an `array` to use for the initial values.

# Examples

<div class="example">

<div class="title">

`Ds\Stack::__construct` example

</div>

```
<?php
$stack = new \Ds\Stack();
print_r($stack);

$stack = new \Ds\Stack([1, 2, 3]);
print_r($stack);
?>

   
```

    Ds\Stack Object
    (
    )
    Ds\Stack Object
    (
        [0] => 3
        [1] => 2
        [2] => 1
    )

       

</div>
