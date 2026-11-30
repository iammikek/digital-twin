<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::get

Returns the value at a given index

# Description

    mixed Ds\Set::get(int $index)

Returns the value at a given index.

# Parameters

`index`  
The index to access, starting at 0.

# Return Values

The value at the requested index.

# Errors/Exceptions

`OutOfRangeException` if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Set::get` example

</div>

```
<?php
$set = new \Ds\Set(["a", "b", "c"]);

var_dump($set->get(0));
var_dump($set->get(1));
var_dump($set->get(2));
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

<div class="example">

<div class="title">

`Ds\Set::get` example using array syntax

</div>

```
<?php
$set = new \Ds\Set(["a", "b", "c"]);

var_dump($set[0]);
var_dump($set[1]);
var_dump($set[2]);
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>
