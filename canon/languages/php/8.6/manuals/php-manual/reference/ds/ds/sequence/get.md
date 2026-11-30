<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/sequence/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Sequence::get

Returns the value at a given index

# Description

    mixed Ds\Sequence::get(int $index)

Returns the value at a given index.

# Parameters

`index`  
The index to access, starting at 0.

# Return Values

The value at the requested index.

# Errors/Exceptions

OutOfRangeException if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Sequence::get` example

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);

var_dump($sequence->get(0));
var_dump($sequence->get(1));
var_dump($sequence->get(2));
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

<div class="example">

<div class="title">

`Ds\Sequence::get` example using array syntax

</div>

```
<?php
$sequence = new \Ds\Vector(["a", "b", "c"]);

var_dump($sequence[0]);
var_dump($sequence[1]);
var_dump($sequence[2]);
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>
