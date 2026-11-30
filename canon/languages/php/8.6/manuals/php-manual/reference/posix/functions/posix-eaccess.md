<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-eaccess.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_eaccess

Determine accessibility of a file

# Description

    bool posix_eaccess(string $filename, [int $flags = 0])

`posix_eaccess` checks the effective user's permission of a file

# Parameters

`filename`  
The name of a file to be tested.

`flags`  
A mask consisting of one or more of `POSIX_F_OK`, `POSIX_R_OK`, `POSIX_W_OK` and `POSIX_X_OK`.

`POSIX_R_OK`, `POSIX_W_OK` and `POSIX_X_OK` request checking whether the file exists and has read, write and execute permissions, respectively. `POSIX_F_OK` just requests checking for the existence of the file.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Checks the effective user/group for a file, differing from `posix_access` which checks from the real user/group. |

# Examples

<div class="example">

<div class="title">

`posix_eaccess` example

</div>

This example will check if the \$file is readable and writable, otherwise will print an error message.

```
<?php

$file = 'some_file';

if (posix_eaccess($file, POSIX_R_OK | POSIX_W_OK)) {
    echo 'The file is readable and writable!';

} else {
    $error = posix_get_last_error();

    echo "Error $error: " . posix_strerror($error);
}

?>

     
```

</div>

# See Also

`posix_get_last_error`, `posix_strerror`, `posix_access`
