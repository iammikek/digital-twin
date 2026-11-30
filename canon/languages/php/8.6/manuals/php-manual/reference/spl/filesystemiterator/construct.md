<!-- Source: PHP Documentation, php/doc-en, reference/spl/filesystemiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilesystemIterator::\_\_construct

Constructs a new filesystem iterator

# Description

<div data-wrapper="1" role="FilesystemIterator">

public

</div>

<div data-wrapper="1" role="FilesystemIterator">

FilesystemIterator::\_\_construct

</div>

<div data-wrapper="1" role="FilesystemIterator">

string

</div>

<div data-wrapper="1" role="FilesystemIterator">

directory

</div>

<div data-wrapper="1" role="FilesystemIterator">

int

</div>

<div data-wrapper="1" role="FilesystemIterator">

flags

</div>

<div data-wrapper="1" role="FilesystemIterator">

FilesystemIterator::KEY_AS_PATHNAME \| FilesystemIterator::CURRENT_AS_FILEINFO \| FilesystemIterator::SKIP_DOTS

</div>

Constructs a new filesystem iterator from the `directory`.

# Parameters

`directory`  
The path of the filesystem item to be iterated over.

`flags`  
Flags may be provided which will affect the behavior of some methods. A list of the flags can found under [FilesystemIterator predefined constants](#filesystemiterator.constants). They can also be set later with FilesystemIterator::setFlags

# Errors/Exceptions

Throws an `UnexpectedValueException` if the `directory` does not exist.

Throws a `ValueError` if the `directory` is an empty string.

# Changelog

| Version | Description |
|----|----|
| 8.2.0 | Prior to PHP 8.2.0, `FilesystemIterator::SKIP_DOTS` was always set and could not be removed. |
| 8.0.0 | Now throws a `ValueError` if `directory` is an empty string; previously it threw a `RuntimeException`. |

# Examples

<div class="example">

<div class="title">

`FilesystemIterator::__construct` example

</div>

```
<?php
$it = new FilesystemIterator(dirname(__FILE__), FilesystemIterator::CURRENT_AS_FILEINFO);
foreach ($it as $fileinfo) {
    echo $fileinfo->getFilename() . "\n";
}
?>

    
```

    .
    ..
    apples.jpg
    banana.jpg
    example.php

        

Output of the above example prior to PHP 8.2.0 is similar to:

    apples.jpg
    banana.jpg
    example.php

        

</div>

# See Also

FilesystemIterator::setFlags, DirectoryIterator::\_\_construct
