<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds/set/first.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ds\Set::first

Returns the first value in the set

# Description

    mixed Ds\Set::first()

Returns the first value in the set.

# Parameters

# Return Values

The first value in the set.

# Errors/Exceptions

`UnderflowException` if empty.

# Examples

<div class="example">

<div class="title">

`Ds\Set::first` example

</div>

```
<?php
$set = new \Ds\Set([1, 2, 3]);
var_dump($set->first());
?>

   
```

    int(1)

       

</div>
