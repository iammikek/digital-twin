<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/glob.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

glob

Find pathnames matching a pattern

# Description

    array glob(string $pattern, [int $flags = 0])

The `glob` function searches for all the pathnames matching `pattern` according to the rules used by the libc glob() function, which is similar to the rules used by common shells.

The behavior on Unix systems and macOS is determined by the system's implementation of glob(). On Windows, an implementation that conforms to the POSIX 1003.2 definition for glob() is used, and it includes an extension to handle the `[!...]` convention for negating a range.

# Parameters

`pattern`  
The pattern. No tilde expansion or parameter substitution is done.

Special characters:

- `*` - Matches zero or more characters.

- `?` - Matches exactly one character (any character).

- `[...]` - Matches one character from a group of characters. If the first character is `!`, matches any character not in the group.

- `{a,b,c}` - Matches one string from a group of strings delimited by a comma when the `GLOB_BRACE` flag is used.

- `\` - Escapes the following character, except when the `GLOB_NOESCAPE` flag is used.

`flags`  
Any of the `GLOB_*` constants.

# Return Values

Returns an array containing the matched files/directories, an empty array if no file matched or `false` on error. Unless `GLOB_NOSORT` was used, the names will be sorted alphanumerically.

# Examples

<div class="example">

<div class="title">

Convenient way how `glob` can replace `opendir` and friends.

</div>

```
<?php
foreach (glob("*.txt") as $filename) {
    echo "$filename size " . filesize($filename) . "\n";
}
?>

    
```

    funclist.txt size 44686
    funcsummary.txt size 267625
    quickref.txt size 137820

        

</div>

<div class="example">

<div class="title">

Example with a more complex pattern

</div>

```
<?php
foreach (glob("path/*/*.{txt,md}", \GLOB_BRACE) as $filename) {
    echo "$filename\n";
}
?>

    
```

    path/docs/mailinglist-rules.md
    path/docs/README.md
    path/docs/release-process.md
    path/pear/install-pear.txt
    path/Zend/README.md

        

</div>

# Notes

> [!NOTE]
> This function isn't available on some systems (e.g. old Sun OS).

# See Also

`opendir`, `readdir`, `closedir`, `fnmatch`
