<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/capacity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::capacity

Returns the current capacity

# Description

    int Ds\Sequence::capacity()

Returns the current capacity.

# Parameters

# Return Values

The current capacity.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::capacity` example

</div>

```
<?php
$sequence = new \Ds\Vector();
var_dump($sequence->capacity());

$sequence->push(...range(1, 50));
var_dump($sequence->capacity());

$sequence[] = "a";
var_dump($sequence->capacity());
?>

   
```

    int(10)
    int(50)
    int(75)

       

</div>
