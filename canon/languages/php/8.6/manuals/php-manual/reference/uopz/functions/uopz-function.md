<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-function.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_function

Creates a function at runtime

# Description

    void uopz_function(string $function, Closure $handler, [int $modifiers])

    void uopz_function(string $class, string $function, Closure $handler, [int $modifiers])

Creates a function at runtime

# Parameters

`class`  
The name of the class to receive the new function

`function`  
The name of the function

`handler`  
The Closure for the function

`modifiers`  
The modifiers for the function, by default copied or ZEND_ACC_PUBLIC

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_function` example

</div>

```
<?php
uopz_function("my_strlen", function($arg) {
    return strlen($arg);
});
echo my_strlen("Hello World");
?>

   
```

    11

       

</div>

<div class="example">

<div class="title">

`uopz_function` class example

</div>

```
<?php
class My {}

uopz_function(My::class, "strlen", function($arg) {
    return strlen($arg);
}, ZEND_ACC_STATIC);

echo My::strlen("Hello World");
?>

   
```

    11

       

</div>
