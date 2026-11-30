<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/mkdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mkdir

Makes directory

# Description

    bool mkdir(string $directory, [int $permissions = 0777], [bool $recursive = false], [resource $context = null])

Attempts to create the directory specified by `directory`.

# Parameters

`directory`  
The directory path.

`permissions`  
The permissions are 0777 by default, which means the widest possible access. For more information on permissions, read the details on the `chmod` page.

> [!NOTE]
> `permissions` is ignored on Windows.

Note that you probably want to specify the `permissions` as an octal number, which means it should have a leading zero. The `permissions` is also modified by the current umask, which you can change using `umask`.

`recursive`  
If `true`, then any parent directories to the `directory` specified will also be created, with the same permissions.

`context`  

# Return Values

> [!NOTE]
> If the directory to be created already exists, that is considered an error and `false` will still be returned. Use `is_dir` or `file_exists` to check if the directory already exists before trying to create it.

# Errors/Exceptions

Emits an `E_WARNING` level error if the directory already exists.

Emits an `E_WARNING` level error if the relevant permissions prevent creating the directory.

# Examples

<div class="example">

<div class="title">

`mkdir` example

</div>

```
<?php
mkdir("/path/to/my/dir", 0700);
?>

    
```

</div>

<div class="example">

<div class="title">

`mkdir` using the `recursive` parameter

</div>

```
<?php
// Desired directory structure
$structure = './depth1/depth2/depth3/';

// To create the nested structure, the $recursive parameter 
// to mkdir() must be specified.

if (!mkdir($structure, 0777, true)) {
    die('Failed to create directories...');
}

// ...
?>

    
```

</div>

# See Also

`is_dir`, `rmdir`, `umask`
