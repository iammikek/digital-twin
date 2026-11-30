<!-- Source: PHP Documentation, php/doc-en, reference/taint/functions/is-tainted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_tainted

Check whether a string is tainted

# Description

    bool is_tainted(string $string)

Checks whether the given value carries the taint mark. Only strings can ever be tainted; any other type returns `false`.

# Parameters

`string`  
The value to check.

# Return Values

Returns `true` if the value is a tainted string, `false` otherwise. Always returns `false` when [taint.enable](#ini.taint.enable) is off.

# Examples

<div class="example">

<div class="title">

`is_tainted` example

</div>

```
<?php
$name = $_GET['name'] ?? 'world';
var_dump(is_tainted($name));
?>

   
```

    bool(true)

       

</div>

# See Also

`taint`, `untaint`
