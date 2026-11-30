<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/realpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

realpath

Returns canonicalized absolute pathname

# Description

    string realpath(string $path)

`realpath` expands all symbolic links and resolves references to `/./`, `/../` and extra `/` characters in the input `path` and returns the canonicalized absolute pathname.

# Parameters

`path`  
The path being checked.

> [!NOTE]
> Whilst a path must be supplied, the value can be an empty string. In this case, the value is interpreted as the current directory.

# Return Values

Returns the canonicalized absolute pathname on success. The resulting path will have no symbolic link, `/./` or `/../` components. Trailing delimiters, such as `\` and `/`, are also removed.

`realpath` returns `false` on failure, e.g. if the file does not exist.

> [!NOTE]
> The running script must have executable permissions on all directories in the hierarchy, otherwise `realpath` will return `false`.

> [!NOTE]
> For case-insensitive filesystems `realpath` may or may not normalize the character case.

> [!NOTE]
> The function `realpath` will not work for a file which is inside a Phar as such path would be a virtual path, not a real one.

> [!NOTE]
> On Windows, junctions and symbolic links to directories are only expanded by one level.

# Examples

<div class="example">

<div class="title">

`realpath` example

</div>

```
<?php
chdir('/var/www/');
echo realpath('./../../etc/passwd') . PHP_EOL;

echo realpath('/tmp/') . PHP_EOL;
?>

    
```

    /etc/passwd
    /tmp

        

</div>

<div class="example">

<div class="title">

`realpath` on Windows

</div>

On windows `realpath` will change unix style paths to windows style.

```
<?php
echo realpath('/windows/system32'), PHP_EOL;

echo realpath('C:\Program Files\\'), PHP_EOL;
?>

    
```

    C:\WINDOWS\System32
    C:\Program Files

        

</div>

# See Also

`basename`, `dirname`, `pathinfo`
