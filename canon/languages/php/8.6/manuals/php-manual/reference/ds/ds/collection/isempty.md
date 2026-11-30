<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/collection/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Collection::isEmpty

Returns whether the collection is empty

# Description

    bool Ds\Collection::isEmpty()

Returns whether the collection is empty.

# Parameters

# Return Values

Returns `true` if the collection is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Collection::isEmpty` example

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
