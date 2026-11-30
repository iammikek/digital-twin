<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::set

Updates a value at a given index

# Description

    void Ds\Deque::set(int $index, mixed $value)

Updates a value at a given index.

# Parameters

`index`  
The index of the value to update.

`value`  
The new value.

# Return Values

# Errors/Exceptions

`OutOfRangeException` if the index is not valid.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::set` example

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

$deque->set(1, "_");
print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => a
        [1] => _
        [2] => c
    )

       

</div>

<div class="example">

<div class="title">

`Ds\Deque::set` example using array syntax

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c"]);

$deque[1] = "_";
print_r($deque);
?>

   
```

    Ds\Deque Object
    (
        [0] => a
        [1] => _
        [2] => c
    )

       

</div>
