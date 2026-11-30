<!-- Source: PHP Documentation, php/doc-en, reference/spl/globiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GlobIterator::\_\_construct

Construct a directory using glob

# Description

<div data-wrapper="1" role="GlobIterator">

public

</div>

<div data-wrapper="1" role="GlobIterator">

GlobIterator::\_\_construct

</div>

<div data-wrapper="1" role="GlobIterator">

string

</div>

<div data-wrapper="1" role="GlobIterator">

pattern

</div>

<div data-wrapper="1" role="GlobIterator">

int

</div>

<div data-wrapper="1" role="GlobIterator">

flags

</div>

<div data-wrapper="1" role="GlobIterator">

FilesystemIterator::KEY_AS_PATHNAME \| FilesystemIterator::CURRENT_AS_FILEINFO

</div>

Constructs a new directory iterator from a glob expression.

# Parameters

`pattern`  
A `glob` pattern.

`flags`  
Option flags, the flags may be a bitmask of the `FilesystemIterator` constants.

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

`GlobIterator` example

</div>

```
<?php
$iterator = new GlobIterator('*.dll', FilesystemIterator::KEY_AS_FILENAME);

if (!$iterator->count()) {
    echo 'No matches';
} else {
    $n = 0;

    printf("Matched %d item(s)\r\n", $iterator->count());

    foreach ($iterator as $item) {
        printf("[%d] %s\r\n", ++$n, $iterator->key());
    }
}
?>

    
```

    Matched 2 item(s)
    [1] php5ts.dll
    [2] php_gd2.dll

        

</div>

# See Also

DirectoryIterator::\_\_construct, GlobIterator::count, `glob`
