<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/isdirectory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::isDirectory

Test whether an entry represents a directory

# Description

    bool RarEntry::isDirectory()

Tests whether the current entry is a directory.

# Parameters

# Return Values

Returns `true` if this entry is a directory and `false` otherwise.

# Notes

This function is only available starting with version 2.0.0, but one can also test whether an entry is a directory by checking the entry attributes, like this (only works for files compressed in RAR for Windows or Unix):

```
<?php
//...
//Open file, get entry and store in variable $e...
//...

$isDirectory = (bool) ((($e->getHostOs() == RAR_HOST_WIN32) && ($e->getAttr() & 0x10)) ||
    (($e->getHostOs() == RAR_HOST_UNIX) && (($e->getAttr() & 0xf000) == 0x4000)));
?>

  
```
