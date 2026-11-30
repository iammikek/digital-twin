<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-get-hook.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_get_hook

Gets previously set hook on function or method

# Description

    Closure uopz_get_hook(string $function)

    Closure uopz_get_hook(string $class, string $function)

Gets the previously set hook on a function or method.

# Parameters

`class`  
The name of the class.

`function`  
The name of the function or method.

# Return Values

Returns the previously set hook on a function or method, or `null` if no hook has been set.

# Examples

<div id="uopz-get-hook.example.basic" class="example">

<div class="title">

Basic `uopz_get_hook` Usage

</div>

```
<?php
function foo() {
    echo 'foo';
}
uopz_set_hook('foo', function () {echo 'bar';});
var_dump(uopz_get_hook('foo'));
?>

   
```

    object(Closure)#2 (0) {
    }

       

</div>

# See Also

uopz_set_hook

uopz_unset_hook
