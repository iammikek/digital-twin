<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/get-include-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_include_path

Gets the current include_path configuration option

# Description

    string get_include_path()

Gets the current [include_path](#ini.include-path) configuration option value.

# Parameters

# Return Values

Returns the path, as a string, .

# Examples

<div class="example">

<div class="title">

`get_include_path` example

</div>

```
<?php
echo get_include_path();

// Or using ini_get()
echo ini_get('include_path');
?>

    
```

</div>

# See Also

`ini_get`, `restore_include_path`, `set_include_path`, `include`
