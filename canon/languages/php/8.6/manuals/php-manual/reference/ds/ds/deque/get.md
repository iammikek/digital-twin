<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::get

Returns the value at a given index

# Description

    mixed Ds\Deque::get(int $index)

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

`Ds\Deque::get` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

var_dump($deque->get(0));
var_dump($deque->get(1));
var_dump($deque->get(2));
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>

<div class="example">

<div class="title">

`Ds\Deque::get` example using array syntax

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

var_dump($deque[0]);
var_dump($deque[1]);
var_dump($deque[2]);
?>

   
```

    string(1) "a"
    string(1) "b"
    string(1) "c"

       

</div>
