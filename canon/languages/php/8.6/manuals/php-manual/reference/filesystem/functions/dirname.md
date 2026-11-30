<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/dirname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

dirname

Returns a parent directory's path

# Description

    string dirname(string $path, [int $levels = 1])

Given a string containing the path of a file or directory, this function will return the parent directory's path that is `levels` up from the current directory.

> [!NOTE]
> `dirname` operates naively on the input string, and is not aware of the actual filesystem, or path components such as "`..`".

> [!CAUTION]
> On Windows, `dirname` assumes the currently set codepage, so for it to see the correct directory name with multibyte character paths, the matching codepage must be set. If `path` contains characters which are invalid for the current codepage, the behavior of `dirname` is undefined.
>
> On other systems, `dirname` assumes `path` to be encoded in an ASCII compatible encoding. Otherwise, the behavior of the function is undefined.

# Parameters

`path`  
A path.

On Windows, both slash (`/`) and backslash (`\`) are used as directory separator character. In other environments, it is the forward slash (`/`).

`levels`  
The number of parent directories to go up.

This must be an integer greater than 0.

# Return Values

Returns the path of a parent directory. If there are no slashes in `path`, a dot ('`.`') is returned, indicating the current directory. Otherwise, the returned string is `path` with any trailing `/component` removed.

> [!CAUTION]
> Be careful when using this function in a loop that can reach the top-level directory as this can result in an infinite loop.
>
> <div class="informalexample">
>
> ```
> <?php
> dirname('.');    // Will return '.'.
> dirname('/');    // Will return `\` on Windows and '/' on *nix systems.
> dirname('\\');   // Will return `\` on Windows and '.' on *nix systems.
> dirname('C:\\'); // Will return 'C:\' on Windows and '.' on *nix systems.
> ?>
>
>      
> ```
>
> </div>

# Errors/Exceptions

Throws a ValueError if `levels` is less than `1`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `levels` is less than `1`. Previously, an `E_WARNING` was raised and `null` was returned. |

# Examples

<div class="example">

<div class="title">

`dirname` example

</div>

```
<?php
echo dirname("/etc/passwd") . PHP_EOL;
echo dirname("/etc/") . PHP_EOL;
echo dirname(".") . PHP_EOL;
echo dirname("C:\\") . PHP_EOL;
echo dirname("/usr/local/lib", 2);

    
```

    /etc
    / (or \ on Windows)
    .
    C:\
    /usr

        

</div>

# See Also

`basename`, `pathinfo`, `realpath`
