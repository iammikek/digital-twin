<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-unset-return.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_unset_return

Unsets a previously set return value for a function

# Description

    bool uopz_unset_return(string $function)

    bool uopz_unset_return(string $class, string $function)

Unsets the return value of the `function` previously set by uopz_set_return.

# Parameters

`class`  
The name of the class containing the function

`function`  
The name of the function

# Return Values

True on success

# Examples

<div class="example">

<div class="title">

`uopz_unset_return` example

</div>

```
<?php
uopz_set_return("strlen", 42);
$len = strlen("Banana");
uopz_unset_return("strlen");
echo $len + strlen("Banana");
?>

   
```

    48

       

</div>
