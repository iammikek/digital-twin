<!-- Source: PHP Documentation, php/doc-en, reference/exec/functions/escapeshellarg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

escapeshellarg

Escape a string to be used as a shell argument

# Description

    string escapeshellarg(string $arg)

`escapeshellarg` adds single quotes around a string and quotes/escapes any existing single quotes allowing you to pass a string directly to a shell function and having it be treated as a single safe argument. This function should be used to escape individual arguments to shell functions coming from user input. The shell functions include `exec`, `system` and the [backtick operator](#language.operators.execution).

On Windows, `escapeshellarg` instead replaces percent signs, exclamation marks (delayed variable substitution) and double quotes with spaces and adds double quotes around the string. Furthermore, each streak of consecutive backslashes (`\`) is escaped by one additional backslash.

The behavior of this function with multibyte strings depends on the current `LC_CTYPE` locale setting. Unrecognized characters will be discarded. See `setlocale`.

# Parameters

`arg`  
The argument that will be escaped.

# Return Values

The escaped string.

# Errors/Exceptions

Throws a ValueError if `arg` contains null bytes, or if `arg` or the escaped argument is longer than the maximum command line length allowed by the system.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | If `arg` or the escaped argument is too long, `escapeshellarg` now throws a ValueError. Previously a fatal `E_ERROR` was raised. |
| 8.0.0 | If `arg` contains null bytes, `escapeshellarg` now throws a ValueError. Previously a fatal `E_ERROR` was raised. |

# Examples

<div class="example">

<div class="title">

`escapeshellarg` example

</div>

```
<?php
system('ls '.escapeshellarg($dir));
?>

    
```

</div>

# See Also

`setlocale`, `escapeshellcmd`, `exec`, `popen`, `system`, [backtick operator](#language.operators.execution)
