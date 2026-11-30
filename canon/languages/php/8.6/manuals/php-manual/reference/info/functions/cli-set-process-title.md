<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/cli-set-process-title.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cli_set_process_title

Sets the process title

# Description

    bool cli_set_process_title(string $title)

Sets the process title visible in tools such as `top` and `ps`. This function is available only in [CLI](#features.commandline) mode.

# Parameters

`title`  
The new title.

# Return Values

# Errors/Exceptions

An `E_WARNING` will be generated if the operating system is unsupported.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `cli_set_process_title` will now emit an `E_WARNING` when setting a process title that is too long; previously the title would be truncated. |

# Examples

<div class="informalexample">

```
<?php
$title = "My Amazing PHP Script";
$pid = getmypid(); // you can use this to see your process title in ps

if (!cli_set_process_title($title)) {
    echo "Unable to set process title for PID $pid...\n";
    exit(1);
} else {
    echo "The process title '$title' for PID $pid has been set for your process!\n";
    sleep(5);
}
?>

   
```

</div>

# See Also

cli_get_process_title
