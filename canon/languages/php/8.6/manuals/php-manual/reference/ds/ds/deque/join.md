<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/deque/join.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Deque::join

Joins all values together as a string

# Description

    string Ds\Deque::join([string $glue])

Joins all values together as a string using an optional separator between each value.

# Parameters

`glue`  
An optional string to separate each value.

# Return Values

All values of the deque joined together as a string.

# Examples

<div class="example">

<div class="title">

`Ds\Deque::join` example using a separator string

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c", 1, 2, 3]);

var_dump($deque->join("|"));
?>

   
```

    string(11) "a|b|c|1|2|3"

       

</div>

<div class="example">

<div class="title">

`Ds\Deque::join` example without a separator string

</div>

```
<?php
$deque = new \Ds\Deque(["a", "b", "c", 1, 2, 3]);

var_dump($deque->join());
?>

   
```

    string(11) "abc123"

       

</div>
