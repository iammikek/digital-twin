<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/set-include-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

set_include_path

Sets the include_path configuration option

# Description

    string set_include_path(string $include_path)

Sets the [include_path](#ini.include-path) configuration option for the duration of the script.

# Parameters

`include_path`  
The new value for the [include_path](#ini.include-path)

# Return Values

Returns the old [include_path](#ini.include-path) on success.

# Examples

<div class="example">

<div class="title">

`set_include_path` example

</div>

```
<?php
set_include_path('/usr/lib/pear');

// Or using ini_set()
ini_set('include_path', '/usr/lib/pear');
?>

    
```

</div>

<div class="example">

<div class="title">

Adding to the include path

</div>

Making use of the `PATH_SEPARATOR` constant, it is possible to extend the include path regardless of the operating system.

In this example we add `/usr/lib/pear` to the end of the existing `include_path`.

```
<?php
$path = '/usr/lib/pear';
set_include_path(get_include_path() . PATH_SEPARATOR . $path);
?>

    
```

</div>

# See Also

`ini_set`, `get_include_path`, `restore_include_path`, `include`
