<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-set-return.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_set_return

Provide a return value for an existing function

# Description

    bool uopz_set_return(string $function, mixed $value, [bool $execute = false])

    bool uopz_set_return(string $class, string $function, mixed $value, [bool $execute = false])

Sets the return value of the `function` to `value`. If `value` is a Closure and `execute` is set, the Closure will be executed in place of the original function. It is possible to call the original function from the Closure.

> [!NOTE]
> This function replaces uopz_rename.

# Parameters

`class`  
The name of the class containing the function

`function`  
The name of an existing function

`value`  
The value the function should return. If a Closure is provided and the execute flag is set, the Closure will be executed in place of the original function.

`execute`  
If true, and a Closure was provided as the value, the Closure will be executed in place of the original function.

# Return Values

True if succeeded, false otherwise.

# Examples

<div class="example">

<div class="title">

`uopz_set_return` example

</div>

```
<?php
uopz_set_return("strlen", 42);
echo strlen("Banana");
?>

   
```

    42

       

</div>

<div class="example">

<div class="title">

`uopz_set_return` example

</div>

```
<?php
uopz_set_return("strlen", function($str) { return strlen($str) * 2; }, true );
echo strlen("Banana");
?>

   
```

    12

       

</div>

<div class="example">

<div class="title">

`uopz_set_return` class example

</div>

```
<?php
class My {
    public static function strlen($arg) {
        return strlen($arg);
    }
}
uopz_set_return(My::class, "strlen", function($str) { return strlen($str) * 2; }, true );
echo My::strlen("Banana");
?>

   
```

    12

       

</div>
