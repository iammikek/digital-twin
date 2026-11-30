<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::contains

Determines if the deque contains given values

# Description

    bool Ds\Deque::contains(mixed $values)

Determines if the deque contains all values.

# Parameters

`values`  
Values to check.

# Return Values

`false` if any of the provided `values` are not in the deque, `true` otherwise.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::contains` example

</div>

```
<?php
$deque = new \Ds\Deque(['a', 'b', 'c', 1, 2, 3]);

var_dump($deque->contains('a'));                // true
var_dump($deque->contains('a', 'b'));           // true
var_dump($deque->contains('c', 'd'));           // false

var_dump($deque->contains(...['c', 'b', 'a'])); // true

// Always strict
var_dump($deque->contains(1));                  // true
var_dump($deque->contains('1'));                // false

var_dump($deque->contains(...[]));                 // true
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
