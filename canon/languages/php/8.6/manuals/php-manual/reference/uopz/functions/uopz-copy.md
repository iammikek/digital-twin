<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_copy

Copy a function

# Description

    Closure uopz_copy(string $function)

    Closure uopz_copy(string $class, string $function)

Copy a function by name

# Parameters

`class`  
The name of the class containing the function to copy

`function`  
The name of the function

# Return Values

A Closure for the specified function

# Examples

<div class="example">

<div class="title">

`uopz_copy` example

</div>

```
<?php
$strtotime = uopz_copy('strtotime');

uopz_function("strtotime", function($arg1, $arg2) use($strtotime) {
    /* can call original strtotime from here */
    var_dump($arg1);
});

var_dump(strtotime('dummy'));
?>

   
```

    string(5) "dummy"

       

</div>
