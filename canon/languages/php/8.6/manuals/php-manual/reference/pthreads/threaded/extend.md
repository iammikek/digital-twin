<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/extend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::extend

Runtime Manipulation

# Description

    bool Threaded::extend(string $class)

Makes thread safe standard class at runtime

# Parameters

`class`  
The class to extend

# Return Values

# Examples

<div class="example">

<div class="title">

Runtime inheritance

</div>

```
<?php
class My {}

Threaded::extend(My::class);

$my = new My();

var_dump($my instanceof Threaded);
?>

   
```

    bool(true)

       

</div>
