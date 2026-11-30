<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/buildFromDirectory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::buildFromDirectory

Construct a tar/zip archive from the files within a directory

# Description

    array PharData::buildFromDirectory(string $directory, [string $pattern = ""])

Populate a tar/zip archive from directory contents. The optional second parameter is a regular expression (pcre) that is used to exclude files. Any filename that matches the regular expression will be included, all others will be excluded. For more fine-grained control, use `PharData::buildFromIterator`.

# Parameters

`directory`  
The full or relative path to the directory that contains all files to add to the archive.

`pattern`  
An optional pcre regular expression that is used to filter the list of files. Only file paths matching the regular expression will be included in the archive.

# Return Values

`Phar::buildFromDirectory` returns an associative array mapping internal path of file to the full path of the file on the filesystem, .

# Errors/Exceptions

This method throws `BadMethodCallException` when unable to instantiate the internal directory iterators, or a `PharException` if there were errors saving the phar archive.

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.1.0   | PharData::buildFromDirectory no longer returns `false`. |

# Examples

<div class="example">

<div class="title">

A `PharData::buildFromDirectory` example

</div>

```
    
<?php
$phar = new PharData('project.tar');
// add all files in the project
$phar->buildFromDirectory(dirname(__FILE__) . '/project');

$phar2 = new PharData('project2.zip');
// add all files in the project, only include php files
$phar2->buildFromDirectory(dirname(__FILE__) . '/project', '/\.php$/');
?>
    
   
```

</div>

# See Also

`Phar::buildFromDirectory`, `PharData::buildFromIterator`
