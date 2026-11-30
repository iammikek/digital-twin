<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::last

Returns the last value in the set

# Description

    mixed Ds\Set::last()

Returns the last value in the set.

# Parameters

# Return Values

The last value in the set.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Set::last` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);
var_dump($set->last());
?>

   
```

    int(3)

       

</div>
