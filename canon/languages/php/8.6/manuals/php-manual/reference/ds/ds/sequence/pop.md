<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::pop

Removes and returns the last value

# Description

    mixed Ds\Sequence::pop()

Removes and returns the last value.

# Parameters

# Return Values

The removed last value.

# Errors/Exceptions

UnderflowException if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::pop` example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2, 3]);

var_dump($sequence->pop());
var_dump($sequence->pop());
var_dump($sequence->pop());
?>

   
```

    int(3)
    int(2)
    int(1)

       

</div>
