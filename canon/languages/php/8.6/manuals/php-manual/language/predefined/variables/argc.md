<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/argc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$argc

</div>

<div data-wrapper="1" role="variable">

The number of arguments passed to script

</div>

# Description

<div data-wrapper="1" role="variable">

Contains the number of arguments passed to the current script when running from the [command line](#features.commandline).

</div>

> [!NOTE]
> The script's filename is always passed as an argument to the script, therefore the minimum value of `$argc` is `1`.

> [!NOTE]
> This variable is not available when [register_argc_argv](#ini.register-argc-argv) is disabled.

# Examples

<div id="variable.argc.basic" class="example" role="variable">

<div class="title">

`$argc` example

</div>

```
<?php
var_dump($argc);
?>

    
```

When executing the example with: php script.php arg1 arg2 arg3

    int(4)

        

</div>

# Notes

> [!NOTE]
> This is also available as `$_SERVER['argc']`.

# See Also

<div data-wrapper="1" role="variable">

`getopt`, [`$argv`](#reserved.variables.argv)

</div>
