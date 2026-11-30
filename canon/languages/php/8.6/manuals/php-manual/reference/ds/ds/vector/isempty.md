<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/vector/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Vector::isEmpty

Returns whether the vector is empty

# Description

    bool Ds\Vector::isEmpty()

Returns whether the vector is empty.

# Parameters

# Return Values

Returns `true` if the vector is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Vector::isEmpty` example

</div>

```
<?php
$a = new \Ds\Vector([1, 2, 3]);
$b = new \Ds\Vector();

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>
