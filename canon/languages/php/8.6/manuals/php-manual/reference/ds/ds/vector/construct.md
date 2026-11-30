<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::\_\_construct

Creates a new instance

# Description

public

Ds\Vector::\_\_construct

mixed

values

Creates a new instance, using either a `traversable` object or an `array` for the initial `values`.

# Parameters

`values`  
A traversable object or an `array` to use for the initial values.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::__construct` example

</div>

```
<?php
$vector = new \Ds\Vector();
var_dump($vector);


$vector = new \Ds\Vector([1, 2, 3]);
var_dump($vector);
?>

   
```

    object(Ds\Vector)#2 (0) {
    }
    object(Ds\Vector)#2 (3) {
      [0]=>
      int(1)
      [1]=>
      int(2)
      [2]=>
      int(3)
    }

       

</div>
