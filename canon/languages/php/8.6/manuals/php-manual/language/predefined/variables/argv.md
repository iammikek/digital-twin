<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/argv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$argv

</div>

<div data-wrapper="1" role="variable">

Array of arguments passed to script

</div>

# Description

<div data-wrapper="1" role="variable">

Contains an `array` of all the arguments passed to the script when running from the [command line](#features.commandline).

</div>

> [!NOTE]
> The first argument `$argv[0]` is always the name that was used to run the script.

> [!NOTE]
> This variable is not available when [register_argc_argv](#ini.register-argc-argv) is disabled.

> [!WARNING]
> To test if a script is being run from the command line, `php_sapi_name` should be used instead of checking whether `$argv` or `$_SERVER['argv']` is set.

# Examples

<div id="variable.argv.basic" class="example" role="variable">

<div class="title">

`$argv` example

</div>

```
<?php
var_dump($argv);
?>

    
```

When executing the example with: php script.php arg1 arg2 arg3

    array(4) {
      [0]=>
      string(10) "script.php"
      [1]=>
      string(4) "arg1"
      [2]=>
      string(4) "arg2"
      [3]=>
      string(4) "arg3"
    }

        

</div>

# Notes

> [!NOTE]
> This is also available as `$_SERVER['argv']`.

# See Also

<div data-wrapper="1" role="variable">

`getopt`, [`$argc`](#reserved.variables.argc)

</div>
