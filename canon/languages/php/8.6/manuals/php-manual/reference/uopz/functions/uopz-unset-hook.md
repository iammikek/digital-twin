<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-unset-hook.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_unset_hook

Removes previously set hook on function or method

# Description

    bool uopz_unset_hook(string $function)

    bool uopz_unset_hook(string $class, string $function)

Removes the previously set hook on a function or method.

# Parameters

`class`  
The name of the class.

`function`  
The name of the function or method.

# Return Values

# Examples

<div id="uopz-unset-hook.example.basic" class="example">

<div class="title">

Basic `uopz_unset_hook` Usage

</div>

```
<?php
function foo() {
    echo 'foo';
}
uopz_set_hook('foo', function () {echo 'bar';});
foo();
echo PHP_EOL;
uopz_unset_hook('foo');
foo();
?>

   
```

    barfoo
    foo

       

</div>

# See Also

uopz_set_hook

uopz_get_hook
