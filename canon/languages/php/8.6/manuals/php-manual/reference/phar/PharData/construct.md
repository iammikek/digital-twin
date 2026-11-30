<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::\_\_construct

Construct a non-executable tar or zip archive object

# Description

<div data-wrapper="1" role="PharData">

public

</div>

<div data-wrapper="1" role="PharData">

PharData::\_\_construct

</div>

<div data-wrapper="1" role="PharData">

string

</div>

<div data-wrapper="1" role="PharData">

filename

</div>

<div data-wrapper="1" role="PharData">

int

</div>

<div data-wrapper="1" role="PharData">

flags

</div>

<div data-wrapper="1" role="PharData">

FilesystemIterator::SKIP_DOTS \| FilesystemIterator::UNIX_PATHS

</div>

<div data-wrapper="1" role="PharData">

string

</div>

<div data-wrapper="1" role="PharData">

null

</div>

<div data-wrapper="1" role="PharData">

alias

</div>

<div data-wrapper="1" role="PharData">

null

</div>

<div data-wrapper="1" role="PharData">

int

</div>

<div data-wrapper="1" role="PharData">

format

</div>

<div data-wrapper="1" role="PharData">

0

</div>

# Parameters

`filename`  
Path to an existing tar/zip archive or to-be-created archive

`flags`  
Flags to pass to `Phar` parent class `RecursiveDirectoryIterator`.

`alias`  
Alias with which this Phar archive should be referred to in calls to stream functionality.

`format`  
One of the [file format constants](#phar.constants.fileformat) available within the `Phar` class.

# Errors/Exceptions

Throws `BadMethodCallException` if called twice; `UnexpectedValueException` if the Phar archive can't be opened.

# Examples

<div class="example">

<div class="title">

A `PharData::__construct` example

</div>

```
       
<?php
try {
    $p = new PharData('/path/to/my.tar', Phar::CURRENT_AS_FILEINFO | Phar::KEY_AS_FILENAME);
} catch (UnexpectedValueException $e) {
    die('Could not open my.tar');
} catch (BadMethodCallException $e) {
    echo 'technically, this cannot happen';
}
echo file_get_contents('phar:///path/to/my.tar/example.txt');
?>
      
     
```

</div>
