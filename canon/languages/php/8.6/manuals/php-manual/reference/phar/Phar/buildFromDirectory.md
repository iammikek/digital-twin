<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/buildFromDirectory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::buildFromDirectory

Construct a phar archive from the files within a directory

# Description

    array Phar::buildFromDirectory(string $directory, [string $pattern = ""])

Populate a phar archive from directory contents. The optional second parameter is a regular expression (pcre) that is used to exclude files. Any filename that matches the regular expression will be included, all others will be excluded. For more fine-grained control, use `Phar::buildFromIterator`.

# Parameters

`directory`  
The full or relative path to the directory that contains all files to add to the archive.

`pattern`  
An optional pcre regular expression that is used to filter the list of files. Only file paths matching the regular expression will be included in the archive.

# Return Values

`Phar::buildFromDirectory` returns an associative array mapping internal path of file to the full path of the file on the filesystem.

# Errors/Exceptions

This method throws `BadMethodCallException` when unable to instantiate the internal directory iterators, or a `PharException` if there were errors saving the phar archive.

# Changelog

| Version | Description                                         |
|---------|-----------------------------------------------------|
| 8.1.0   | Phar::buildFromDirectory no longer returns `false`. |

# Examples

<div class="example">

<div class="title">

A `Phar::buildFromDirectory` example

</div>

```
    
<?php
// create with alias "project.phar"
$phar = new Phar('project.phar', 0, 'project.phar');
// add all files in the project
$phar->buildFromDirectory(dirname(__FILE__) . '/project');
$phar->setStub($phar->createDefaultStub('cli/index.php', 'www/index.php'));

$phar2 = new Phar('project2.phar', 0, 'project2.phar');
// add all files in the project, only include php files
$phar2->buildFromDirectory(dirname(__FILE__) . '/project', '/\.php$/');
$phar2->setStub($phar->createDefaultStub('cli/index.php', 'www/index.php'));
?>
    
   
```

</div>

# See Also

`Phar::buildFromIterator`
