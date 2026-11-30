<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-del-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_del_function

Deletes previously added function or method

# Description

    bool uopz_del_function(string $function)

    bool uopz_del_function(string $class, string $function, [int $all = true])

Deletes a previously added function or method.

# Parameters

`class`  
The name of the class.

`function`  
The name of the function or method.

`all`  
Whether all classes that descend from `class` will also be affected.

# Return Values

# Errors/Exceptions

`uopz_del_function` throws a `RuntimeException` if the function or method to delete has not been added by `uopz_add_function`.

# Examples

<div id="uopz-del-function.example.basic" class="example">

<div class="title">

Basic `uopz_del_function` Usage

</div>

```
<?php
uopz_add_function('foo', function () {echo 'bar';});
var_dump(function_exists('foo'));
uopz_del_function('foo');
var_dump(function_exists('foo'));
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

uopz_add_function

uopz_unset_return
