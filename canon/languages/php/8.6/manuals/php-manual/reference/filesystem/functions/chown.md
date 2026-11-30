<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/chown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

chown

Changes file owner

# Description

    bool chown(string $filename, string $user)

Attempts to change the owner of the file `filename` to user `user`. Only the superuser may change the owner of a file.

# Parameters

`filename`  
Path to the file.

`user`  
A user name or number.

# Return Values

# Examples

<div class="example">

<div class="title">

Simple `chown` usage

</div>

```
<?php

// File name and username to use
$file_name= "foo.php";
$path = "/home/sites/php.net/public_html/sandbox/" . $file_name ;
$user_name = "root";

// Set the user
chown($path, $user_name);

// Check the result
$stat = stat($path);
print_r(posix_getpwuid($stat['uid']));

?>

    
```

    Array
    (
        [name] => root
        [passwd] => x
        [uid] => 0
        [gid] => 0
        [gecos] => root
        [dir] => /root
        [shell] => /bin/bash
    )

        

</div>

# Notes

> [!NOTE]
> On Windows, this function fails silently when applied on a regular file.

# See Also

`chmod`, `chgrp`
