<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::last

Returns the last value

# Description

    mixed Ds\Sequence::last()

Returns the last value in the sequence.

# Parameters

# Return Values

The last value in the sequence.

# Errors/Exceptions

UnderflowException if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::last` example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2, 3]);
var_dump($sequence->last());
?>

   
```

    int(3)

       

</div>
