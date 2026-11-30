<!-- Source: PHP Documentation, php/doc-en, reference/funchand/functions/function-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

function_exists

Return

true

if the given function has been defined

# Description

    bool function_exists(string $function)

Checks the list of defined functions, both built-in (internal) and user-defined, for `function`.

# Parameters

`function`  
The function name, as a string.

# Return Values

Returns `true` if `function` exists and is a function, `false` otherwise.

> [!NOTE]
> This function will return `false` for constructs, such as `include_once` and `echo`.

# Examples

<div class="example">

<div class="title">

`function_exists` example

</div>

```
<?php
if (function_exists('imap_open')) {
    echo "IMAP functions are available.<br />\n";
} else {
    echo "IMAP functions are not available.<br />\n";
}
?>

    
```

</div>

# Notes

> [!NOTE]
> A function name may exist even if the function itself is unusable due to configuration or compiling options (with the [image](#ref.image) functions being an example).

# See Also

`method_exists`, `is_callable`, `get_defined_functions`, `class_exists`, `extension_loaded`
