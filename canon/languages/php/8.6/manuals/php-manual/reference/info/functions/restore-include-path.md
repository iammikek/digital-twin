<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/restore-include-path.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

restore_include_path

Restores the value of the include_path configuration option

# Description

    void restore_include_path()

Restores the [include_path](#ini.include-path) configuration option back to its original master value as set in `php.ini`

# Parameters

# Return Values

# Changelog

| Version | Description |
|---------|-------------|
| 8.0.0   |             |
| 7.4.0   |             |

# Examples

<div class="example">

<div class="title">

`restore_include_path` example

</div>

```
<?php

echo get_include_path();  // .:/usr/local/lib/php

set_include_path('/inc');

echo get_include_path();  // /inc

restore_include_path();

// Or using ini_restore()
ini_restore('include_path');

echo get_include_path();  // .:/usr/local/lib/php

?>

    
```

</div>

# See Also

`ini_restore`, `get_include_path`, `set_include_path`, `include`
