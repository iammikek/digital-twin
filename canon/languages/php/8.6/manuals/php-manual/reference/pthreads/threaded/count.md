<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::count

Manipulation

# Description

    int Threaded::count()

Returns the number of properties for this object

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Counting the properties of an object

</div>

```
<?php
$safe = new Threaded();

while (count($safe) < 10) {
    $safe[] = count($safe);
}

var_dump(count($safe));
?>

   
```

    int(10)

       

</div>
