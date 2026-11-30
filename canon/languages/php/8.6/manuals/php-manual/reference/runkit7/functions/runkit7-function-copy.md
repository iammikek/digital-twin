<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-function-copy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_function_copy

Copy a function to a new function name

# Description

    bool runkit7_function_copy(string $source_name, string $target_name)

# Parameters

`source_name`  
Name of the existing function

`target_name`  
Name of the new function to copy the definition to

# Return Values

# Examples

<div class="example">

<div class="title">

A `runkit7_function_copy` example

</div>

```
<?php
function original() {
  echo "In a function\n";
}
runkit7_function_copy('original','duplicate');
original();
duplicate();
?>

   
```

    In a function
    In a function

       

</div>

# See Also

runkit7_function_add

runkit7_function_redefine

runkit7_function_rename

runkit7_function_remove
