<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/cli-get-process-title.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cli_get_process_title

Returns the current process title

# Description

    string cli_get_process_title()

Returns the current process title, as set by `cli_set_process_title`. Note that this may not exactly match what is shown in `ps` or `top`, depending on your operating system.

This function is available only in [CLI](#features.commandline) mode.

# Parameters

# Return Values

Return a string with the current process title or `null` on error.

# Errors/Exceptions

An `E_WARNING` will be generated if the operating system is unsupported.

# Examples

<div class="example">

<div class="title">

`cli_get_process_title` example

</div>

```
<?php
echo "Process title: " . cli_get_process_title() . "\n";
?>

    
```

</div>

# See Also

`cli_set_process_title`
