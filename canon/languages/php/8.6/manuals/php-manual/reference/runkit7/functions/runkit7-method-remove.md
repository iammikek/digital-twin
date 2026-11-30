<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-method-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_method_remove

Dynamically removes the given method

# Description

    bool runkit7_method_remove(string $class_name, string $method_name)

# Parameters

`class_name`  
The class in which to remove the method

`method_name`  
The name of the method to remove

# Return Values

# Examples

<div class="example">

<div class="title">

`runkit7_method_remove` example

</div>

```
<?php
class Example {
    function foo() {
        return "foo!\n";
    }

    function bar() {
        return "bar!\n";
    }
}

// Remove the 'foo' method
runkit7_method_remove(
    'Example',
    'foo'
);

echo implode(' ', get_class_methods('Example'));

?>

   
```

    bar

       

</div>

# See Also

runkit7_method_add

runkit7_method_copy

runkit7_method_redefine

runkit7_method_rename

runkit7_function_remove
