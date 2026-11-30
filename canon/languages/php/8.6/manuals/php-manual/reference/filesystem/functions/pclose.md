<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/pclose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pclose

Closes process file pointer

# Description

    int pclose(resource $handle)

Closes a file pointer to a pipe opened by `popen`.

# Parameters

`handle`  
The file pointer must be valid, and must have been returned by a successful call to `popen`.

# Return Values

Returns the termination status of the process that was run. In case of an error then `-1` is returned.

# Examples

<div class="example">

<div class="title">

`pclose` example

</div>

```
<?php
$handle = popen('/bin/ls', 'r');
pclose($handle);
?>

    
```

</div>

# Notes

> [!NOTE]
> `pclose` is internally implemented using the `waitpid(3)` system call. To obtain the real exit status code the `pcntl_wexitstatus` function should be used.

# See Also

`popen`
