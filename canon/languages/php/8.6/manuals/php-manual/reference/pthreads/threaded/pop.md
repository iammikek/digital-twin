<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/pop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::pop

Manipulation

# Description

    bool Threaded::pop()

Pops an item from the objects property table

# Parameters

# Return Values

The last item from the objects property table

# Examples

<div class="example">

<div class="title">

Popping the last item from the property table of a threaded object

</div>

```
<?php
$safe = new Threaded();

while (count($safe) < 10)
    $safe[] = count($safe);

var_dump($safe->pop());
?>

   
```

    int(9)

       

</div>
