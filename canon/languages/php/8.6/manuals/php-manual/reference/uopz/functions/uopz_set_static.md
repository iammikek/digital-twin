<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz_set_static.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_set_static

Sets the static variables in function or method scope

# Description

    void uopz_set_static(string $function, array $static)

    void uopz_set_static(string $class, string $function, array $static)

Sets the static variables in function or method scope.

# Parameters

`class`  
The name of the class.

`function`  
The name of the function or method.

`static`  
The associative `array` of variable names mapped to their values.

# Return Values

# Examples

<div id="uopz-set-static.example.basic" class="example">

<div class="title">

Basic `uopz_set_static` Usage

</div>

```
<?php
function foo() {
    static $bar = 'baz';
    var_dump($bar);
}
uopz_set_static('foo', ['bar' => 'qux']);
foo();
?>

   
```

    string(3) "qux"

       

</div>

# See Also

uopz_get_static
