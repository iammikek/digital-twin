<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-get-return.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_get_return

Gets a previous set return value for a function

# Description

    mixed uopz_get_return(string $function)

    mixed uopz_get_return(string $class, string $function)

Gets the return value of the `function` previously set by uopz_set_return.

# Parameters

`class`  
The name of the class containing the function

`function`  
The name of the function

# Return Values

The return value or Closure previously set.

# Examples

<div class="example">

<div class="title">

`uopz_get_return` example

</div>

```
<?php
uopz_set_return("strlen", 42);
echo uopz_get_return("strlen");
?>

   
```

    42

       

</div>
