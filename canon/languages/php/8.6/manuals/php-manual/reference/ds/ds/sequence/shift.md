<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/shift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::shift

Removes and returns the first value

# Description

    mixed Ds\Sequence::shift()

Removes and returns the first value.

# Parameters

# Return Values

The first value, which was removed.

# Errors/Exceptions

UnderflowException if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::shift` example

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);

var_dump($sequence->shift());
var_dump($sequence->shift());
var_dump($sequence->shift());
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>
