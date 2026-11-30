<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/pair/isempty.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Pair::isEmpty

Returns whether the pair is empty

# Description

    bool Ds\Pair::isEmpty()

Returns whether the pair is empty.

# Parameters

# Return Values

Returns `true` if the pair is empty, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Pair::isEmpty` example

</div>

```
<?php
$a = new \Ds\Pair("a", 1);
$b = new \Ds\Pair();

var_dump($a->isEmpty());
var_dump($b->isEmpty());
?>

   
```

    bool(false)
    bool(true)

       

</div>
