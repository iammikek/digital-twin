<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/shift.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::shift

Manipulation

# Description

    mixed Threaded::shift()

Shifts an item from the objects property table

# Parameters

# Return Values

The first item from the objects property table

# Examples

<div class="example">

<div class="title">

Shifting the first item from the property table of a threaded object

</div>

```
<?php
$safe = new Threaded();

while (count($safe) < 10)
    $safe[] = count($safe);

var_dump($safe->shift());
?>

   
```

    int(0)

       

</div>
