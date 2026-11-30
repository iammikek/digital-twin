<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-set-hook.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_set_hook

Sets hook to execute when entering a function or method

# Description

    bool uopz_set_hook(string $function, Closure $hook)

    bool uopz_set_hook(string $class, string $function, Closure $hook)

Sets a hook to execute when entering a function or method.

# Parameters

`class`  
The name of the class.

`function`  
The name of the function or method.

`hook`  
A closure to execute when entering the function or method.

# Return Values

# Examples

<div id="uopz-set-hook.example.basic" class="example">

<div class="title">

Basic `uopz_set_hook` Usage

</div>

```
<?php
function foo() {
    echo 'foo';
}
uopz_set_hook('foo', function () {echo 'bar';});
foo();
?>

   
```

    barfoo

       

</div>

# See Also

uopz_get_hook

uopz_unset_hook
