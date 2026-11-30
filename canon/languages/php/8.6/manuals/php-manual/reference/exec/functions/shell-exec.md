<!-- Source: PHP Documentation, php/doc-en, reference/exec/functions/shell-exec.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

shell_exec

Execute command via shell and return the complete output as a string

# Description

    string shell_exec(string $command)

This function is identical to the deprecated [backtick operator](#language.operators.execution).

> [!NOTE]
> On Windows, the underlying pipe is opened in text mode which can cause the function to fail for binary output. Consider to use `popen` instead for such cases.

# Parameters

`command`  
The command that will be executed.

# Return Values

A `string` containing the output from the executed command, `false` if the pipe cannot be established or `null` if an error occurs or the command produces no output.

> [!NOTE]
> This function can return `null` both when an error occurs or the program produces no output. It is not possible to detect execution failures using this function. `exec` should be used when access to the program exit code is required.

# Errors/Exceptions

An `E_WARNING` level error is generated when the pipe cannot be established.

Throws a ValueError if `command` is empty or contains null bytes.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | If `command` is empty or contains null bytes, `shell_exec` now throws a ValueError. Previously it emitted an `E_WARNING` and returned `false`. |

# Examples

<div class="example">

<div class="title">

A `shell_exec` example

</div>

```
<?php
$output = shell_exec('ls -lart');
echo "<pre>$output</pre>";
?>

    
```

</div>

# See Also

`exec`, `escapeshellcmd`
