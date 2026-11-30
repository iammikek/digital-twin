<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/interceptFileFuncs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::interceptFileFuncs

Instructs phar to intercept fopen, file_get_contents, opendir, and all of the stat-related functions

# Description

    void Phar::interceptFileFuncs()

instructs phar to intercept `fopen`, `readfile`, `file_get_contents`, `opendir`, and all of the stat-related functions. If any of these functions is called from within a phar archive with a relative path, the call is modified to access a file within the phar archive. Absolute paths are assumed to be attempts to load external files from the filesystem.

This function makes it possible to run PHP applications designed to run off of a hard disk as a phar application.

# Parameters

No parameters.

# Return Values

# Examples

<div class="example">

<div class="title">

A `Phar::interceptFileFuncs` example

</div>

```
<?php
Phar::interceptFileFuncs();
include 'phar://' . __FILE__ . '/file.php';
?>

    
```

</div>

Assuming that this phar is at `/path/to/myphar.phar` and it contains `file.php` and `file2.txt`, if `file.php` contains this code:

<div class="example">

<div class="title">

A `Phar::interceptFileFuncs` example

</div>

```
<?php
echo file_get_contents('file2.txt');
?>

    
```

</div>

Normally PHP would search the current directory for `file2.txt`, which would translate as the directory of file.php, or the current directory of a command-line user. `Phar::interceptFileFuncs` instructs PHP to consider the current directory to be `phar:///path/to/myphar.phar/` and so opens `phar:///path/to/myphar.phar/file2.txt` in the above example code.
