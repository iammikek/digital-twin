<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::first

Returns the first value in the sequence

# Description

    mixed Ds\Sequence::first()

Returns the first value in the sequence.

# Parameters

# Return Values

The first value in the sequence.

# Errors/Exceptions

UnderflowException if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::first` example

</div>

```
<?php
$sequence = new \Ds\Vector([1, 2, 3]);
var_dump($sequence->first());
?>

   
```

    int(1)

       

</div>
