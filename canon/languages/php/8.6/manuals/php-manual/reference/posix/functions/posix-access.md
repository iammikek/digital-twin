<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-access.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_access

Determine accessibility of a file

# Description

    bool posix_access(string $filename, [int $flags = 0])

`posix_access` checks the user's permission of a file.

# Parameters

`filename`  
The name of the file to be tested.

`flags`  
A mask consisting of one or more of `POSIX_F_OK`, `POSIX_R_OK`, `POSIX_W_OK` and `POSIX_X_OK`.

`POSIX_R_OK`, `POSIX_W_OK` and `POSIX_X_OK` request checking whether the file exists and has read, write and execute permissions, respectively. `POSIX_F_OK` just requests checking for the existence of the file.

# Return Values

# Examples

<div class="example">

<div class="title">

`posix_access` example

</div>

This example will check if the \$file is readable and writable, otherwise will print an error message.

```
<?php

$file = 'some_file';

if (posix_access($file, POSIX_R_OK | POSIX_W_OK)) {
    echo 'The file is readable and writable!';

} else {
    $error = posix_get_last_error();

    echo "Error $error: " . posix_strerror($error);
}

?>

    
```

</div>

# See Also

`posix_get_last_error`, `posix_strerror`
