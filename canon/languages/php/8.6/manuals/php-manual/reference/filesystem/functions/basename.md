<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/basename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

basename

Returns trailing name component of path

# Description

    string basename(string $path, [string $suffix = ""])

Given a string containing the path to a file or directory, this function will return the trailing name component.

> [!NOTE]
> `basename` operates naively on the input string, and is not aware of the actual filesystem, or path components such as "`..`".

> [!CAUTION]
> `basename` is locale aware, so for it to see the correct basename with multibyte character paths, the matching locale must be set using the `setlocale` function. If `path` contains characters which are invalid for the current locale, the behavior of `basename` is undefined.

# Parameters

`path`  
A path.

On Windows, both slash (`/`) and backslash (`\`) are used as directory separator character. In other environments, it is the forward slash (`/`).

`suffix`  
If the name component ends in `suffix` this will also be cut off.

# Return Values

Returns the base name of the given `path`.

# Examples

<div class="example">

<div class="title">

`basename` example

</div>

```
<?php
echo "1) ".basename("/etc/sudoers.d", ".d").PHP_EOL;
echo "2) ".basename("/etc/sudoers.d").PHP_EOL;
echo "3) ".basename("/etc/passwd").PHP_EOL;
echo "4) ".basename("/etc/").PHP_EOL;
echo "5) ".basename(".").PHP_EOL;
echo "6) ".basename("/");
?>

    
```

    1) sudoers
    2) sudoers.d
    3) passwd
    4) etc
    5) .
    6) 

        

</div>

# See Also

`dirname`, `pathinfo`
