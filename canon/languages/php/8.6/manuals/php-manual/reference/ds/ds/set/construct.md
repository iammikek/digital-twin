<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::\_\_construct

Creates a new instance

# Description

public

Ds\Set::\_\_construct

mixed

values

\[\]

Creates a new instance, using either a `traversable` object or an `array` for the initial `values`.

# Parameters

`values`  
A traversable object or an `array` to use for the initial values.

# Examples

<div class="example">

<div class="title">

`Ds\Set::__construct` example

</div>

```
<?php
$set = new \Ds\Set();
var_dump($set);

$set = new \Ds\Set([1, 2, 3]);
var_dump($set);
?>

   
```

    object(Ds\Set)#1 (0) {
    }
    object(Ds\Set)#2 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
