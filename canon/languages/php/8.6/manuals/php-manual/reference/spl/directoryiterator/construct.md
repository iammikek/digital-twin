<!-- Source: PHP Documentation, php/doc-en, reference/spl/directoryiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DirectoryIterator::\_\_construct

Constructs a new directory iterator from a path

# Description

<div data-wrapper="1" role="DirectoryIterator">

public

</div>

<div data-wrapper="1" role="DirectoryIterator">

DirectoryIterator::\_\_construct

</div>

<div data-wrapper="1" role="DirectoryIterator">

string

</div>

<div data-wrapper="1" role="DirectoryIterator">

directory

</div>

Constructs a new directory iterator from a path.

# Parameters

`directory`  
The path of the directory to traverse.

# Errors/Exceptions

Throws an `UnexpectedValueException` if the `directory` does not exist.

Throws a `ValueError` if the `directory` is an empty string.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a `ValueError` if `directory` is an empty string; previously it threw a `RuntimeException`. |

# Examples

<div class="example">

<div class="title">

A DirectoryIterator::\_\_construct example

</div>

This example will list the contents of the directory containing the script.

```
<?php
$dir = new DirectoryIterator(dirname(__FILE__));
foreach ($dir as $fileinfo) {
    if (!$fileinfo->isDot()) {
        var_dump($fileinfo->getFilename());
    }
}
?>

    
```

</div>

# See Also

`SplFileInfo`, `Iterator`
