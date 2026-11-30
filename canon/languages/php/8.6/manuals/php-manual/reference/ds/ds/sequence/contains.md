<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::contains

Determines if the sequence contains given values

# Description

    bool Ds\Sequence::contains(mixed $values)

Determines if the sequence contains all values.

# Parameters

`values`  
Values to check.

# Return Values

`false` if any of the provided `values` are not in the sequence, `true` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::contains` example

</div>

```
<?php
$sequence = new \Ds\Vector(['a', 'b', 'c', 1, 2, 3]);

var_dump($sequence->contains('a'));                // true
var_dump($sequence->contains('a', 'b'));           // true
var_dump($sequence->contains('c', 'd'));           // false

var_dump($sequence->contains(...['c', 'b', 'a'])); // true

// Always strict
var_dump($sequence->contains(1));                  // true
var_dump($sequence->contains('1'));                // false

var_dump($sequence->contains(...[]));               // true
?>

   
```

    bool(true)
    bool(true)
    bool(false)
    bool(true)
    bool(true)
    bool(false)
    bool(true)

       

</div>
