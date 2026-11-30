<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rename

Renames a file or directory

# Description

    bool rename(string $from, string $to, [resource $context = null])

Attempts to rename `from` to `to`, moving it between directories if necessary. If renaming a file and `to` exists, it will be overwritten. If renaming a directory and `to` exists, this function will emit a warning.

# Parameters

`from`  
The old name.

> [!NOTE]
> The wrapper used in `from` *must* match the wrapper used in `to`.

`to`  
The new name.

> [!NOTE]
> On Windows, if `to` already exists, it must be writable. Otherwise `rename` fails and issues `E_WARNING`.

`context`  

# Return Values

# Examples

<div class="example">

<div class="title">

Example with `rename`

</div>

```
<?php
rename("/tmp/tmp_file.txt", "/home/user/login/docs/my_file.txt");
?>

    
```

</div>

# See Also

`copy`, `unlink`, `move_uploaded_file`
