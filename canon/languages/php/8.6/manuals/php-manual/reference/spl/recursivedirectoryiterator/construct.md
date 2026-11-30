<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivedirectoryiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveDirectoryIterator::\_\_construct

Constructs a RecursiveDirectoryIterator

# Description

<div data-wrapper="1" role="RecursiveDirectoryIterator">

public

</div>

<div data-wrapper="1" role="RecursiveDirectoryIterator">

RecursiveDirectoryIterator::\_\_construct

</div>

<div data-wrapper="1" role="RecursiveDirectoryIterator">

string

</div>

<div data-wrapper="1" role="RecursiveDirectoryIterator">

directory

</div>

<div data-wrapper="1" role="RecursiveDirectoryIterator">

int

</div>

<div data-wrapper="1" role="RecursiveDirectoryIterator">

flags

</div>

<div data-wrapper="1" role="RecursiveDirectoryIterator">

FilesystemIterator::KEY_AS_PATHNAME \| FilesystemIterator::CURRENT_AS_FILEINFO

</div>

Constructs a RecursiveDirectoryIterator for the provided `directory`.

# Parameters

`directory`  
The path of the directory to be iterated over.

`flags`  
Flags may be provided which will affect the behavior of some methods. A list of the flags can found under [FilesystemIterator predefined constants](#filesystemiterator.constants). They can also be set later with FilesystemIterator::setFlags.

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

`RecursiveDirectoryIterator` example

</div>

```
<?php

$directory = '/tmp';

$it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory));

$it->rewind();
while($it->valid()) {

    if (!$it->isDot()) {
        echo 'SubPathName: ' . $it->getSubPathName() . "\n";
        echo 'SubPath:     ' . $it->getSubPath() . "\n";
        echo 'Key:         ' . $it->key() . "\n\n";
    }

    $it->next();
}

?>

    
```

    SubPathName: fruit/apple.xml
    SubPath:     fruit
    Key:         /tmp/fruit/apple.xml

    SubPathName: stuff.xml
    SubPath:     
    Key:         /tmp/stuff.xml

    SubPathName: veggies/carrot.xml
    SubPath:     veggies
    Key:         /tmp/veggies/carrot.xml


        

</div>

# See Also

FilesystemIterator::\_\_construct, RecursiveIteratorIterator::\_\_construct, [FilesystemIterator predefined constants](#filesystemiterator.constants)
