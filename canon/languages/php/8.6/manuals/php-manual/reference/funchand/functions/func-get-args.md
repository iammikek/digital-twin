<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/func-get-args.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

func_get_args

Returns an array comprising a function's argument list

# Description

    array func_get_args()

Gets an array of the function's argument list.

This function may be used in conjunction with `func_get_arg` and `func_num_args` to allow user-defined functions to accept variable-length argument lists.

# Parameters

# Return Values

Returns an array in which each element is a copy of the corresponding member of the current user-defined function's argument list.

# Errors/Exceptions

Generates a warning if called from outside of a user-defined function.

# Examples

<div class="example">

<div class="title">

`func_get_args` example

</div>

```
<?php
function foo()
{
    $numargs = func_num_args();
    echo "Number of arguments: $numargs \n";
    if ($numargs >= 2) {
        echo "Second argument is: " . func_get_arg(1) . "\n";
    }
    $arg_list = func_get_args();
    for ($i = 0; $i < $numargs; $i++) {
        echo "Argument $i is: " . $arg_list[$i] . "\n";
    }
}

foo(1, 2, 3);
?>

    
```

    Number of arguments: 3 
    Second argument is: 2
    Argument 0 is: 1
    Argument 1 is: 2
    Argument 2 is: 3

        

</div>

<div class="example">

<div class="title">

`func_get_args` example of byref and byval arguments

</div>

```
<?php
function byVal($arg) {
    echo 'As passed     : ', var_export(func_get_args()), PHP_EOL;
    $arg = 'baz';
    echo 'After change  : ', var_export(func_get_args()), PHP_EOL;
}

function byRef(&$arg) {
    echo 'As passed     : ', var_export(func_get_args()), PHP_EOL;
    $arg = 'baz';
    echo 'After change  : ', var_export(func_get_args()), PHP_EOL;
}

$arg = 'bar';
byVal($arg);
byRef($arg);
?>

    
```

    As passed     : array (
      0 => 'bar',
    )
    After change  : array (
      0 => 'baz',
    )
    As passed     : array (
      0 => 'bar',
    )
    After change  : array (
      0 => 'baz',
    )
        

</div>

# Notes

> [!NOTE]
> This function returns a copy of the passed arguments only, and does not account for default (non-passed) arguments.

# See Also

[`...` syntax](#functions.variable-arg-list), `func_get_arg`, `func_num_args`, ReflectionFunctionAbstract::getParameters
