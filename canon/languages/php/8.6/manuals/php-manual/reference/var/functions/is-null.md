<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-null.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_null

Finds whether a variable is

null

# Description

    bool is_null(mixed $value)

Finds whether the given variable is `null`.

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is `null`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`is_null` example

</div>

```
<?php

error_reporting(E_ALL);

$foo = NULL;
var_dump(is_null($inexistent), is_null($foo));

?>

    
```

</div>

# See Also

The [`null`](#language.types.null.syntax) type, `isset`, `is_bool`, `is_numeric`, `is_float`, `is_int`, `is_string`, `is_object`, `is_array`
