<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/ini-restore.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ini_restore

Restores the value of a configuration option

# Description

    void ini_restore(string $option)

Restores a given configuration option to its original value.

# Parameters

`option`  
The configuration option name.

# Return Values

# Examples

<div class="example">

<div class="title">

`ini_restore` example

</div>

```
<?php
$setting = 'html_errors';

echo 'Current value for \'' . $setting . '\': ' . ini_get($setting), PHP_EOL;

ini_set($setting, ini_get($setting) ? 0 : 1);
echo 'New value for \'' . $setting . '\': ' . ini_get($setting), PHP_EOL;

ini_restore($setting);
echo 'Original value for \'' . $setting . '\': ' . ini_get($setting), PHP_EOL;
?>

    
```

    Current value for 'html_errors': 1
    New value for 'html_errors': 0
    Original value for 'html_errors': 1

        

</div>

# See Also

`ini_get`, `ini_get_all`, `ini_set`
