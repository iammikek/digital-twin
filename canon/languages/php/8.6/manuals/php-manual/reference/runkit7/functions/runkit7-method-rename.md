<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-method-rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_method_rename

Dynamically changes the name of the given method

# Description

    bool runkit7_method_rename(string $class_name, string $source_method_name, string $target_method_name)

# Parameters

`class_name`  
The class in which to rename the method

`source_method_name`  
The name of the method to rename

`target_method_name`  
The new name to give to the renamed method

# Return Values

# Examples

<div class="example">

<div class="title">

`runkit7_method_rename` example

</div>

```
<?php
class Example {
    function foo() {
        return "foo!\n";
    }
}

// Rename the 'foo' method to 'bar'
runkit7_method_rename(
    'Example',
    'foo',
    'bar'
);

// output renamed function
echo (new Example)->bar();
?>

   
```

    foo!

       

</div>

# See Also

runkit7_method_add

runkit7_method_copy

runkit7_method_redefine

runkit7_method_remove

runkit7_function_rename
