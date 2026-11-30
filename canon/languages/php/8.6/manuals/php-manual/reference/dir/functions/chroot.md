<!-- Source: PHP Documentation, php/doc-en, reference/dir/functions/chroot.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

chroot

Change the root directory

# Description

    bool chroot(string $directory)

Changes the root directory of the current process to `directory`, and changes the current working directory to "/".

This function is only available to GNU and BSD systems, and only when using the CLI, CGI or Embed SAPI. Also, this function requires root privileges.

Calling this function does not change the values of the `__DIR__` and `__FILE__` magic constants.

# Parameters

`directory`  
The path to change the root directory to.

# Return Values

# Examples

<div class="example">

<div class="title">

`chroot` example

</div>

```
<?php
chroot("/path/to/your/chroot/");
echo getcwd();
?>

    
```

    /

        

</div>

# Notes
