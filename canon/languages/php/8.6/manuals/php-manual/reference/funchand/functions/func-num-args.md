<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/func-num-args.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

func_num_args

Returns the number of arguments passed to the function

# Description

    int func_num_args()

Gets the number of arguments passed to the function.

This function may be used in conjunction with `func_get_arg` and `func_get_args` to allow user-defined functions to accept variable-length argument lists.

# Parameters

# Return Values

Returns the number of arguments passed into the current user-defined function.

# Errors/Exceptions

Generates a warning if called from outside of a user-defined function.

# Examples

<div class="example">

<div class="title">

`func_num_args` example

</div>

```
<?php
function foo()
{
    echo "Number of arguments: ", func_num_args(), PHP_EOL;
}

foo(1, 2, 3);   
?>

    
```

    Number of arguments: 3

        

</div>

# Notes

# See Also

[`...` syntax](#functions.variable-arg-list), `func_get_arg`, `func_get_args`, ReflectionFunctionAbstract::getNumberOfParameters
