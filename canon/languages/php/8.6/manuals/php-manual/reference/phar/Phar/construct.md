<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::\_\_construct

Construct a Phar archive object

# Description

<div data-wrapper="1" role="Phar">

public

</div>

<div data-wrapper="1" role="Phar">

Phar::\_\_construct

</div>

<div data-wrapper="1" role="Phar">

string

</div>

<div data-wrapper="1" role="Phar">

filename

</div>

<div data-wrapper="1" role="Phar">

int

</div>

<div data-wrapper="1" role="Phar">

flags

</div>

<div data-wrapper="1" role="Phar">

FilesystemIterator::SKIP_DOTS \| FilesystemIterator::UNIX_PATHS

</div>

<div data-wrapper="1" role="Phar">

string

</div>

<div data-wrapper="1" role="Phar">

null

</div>

<div data-wrapper="1" role="Phar">

alias

</div>

<div data-wrapper="1" role="Phar">

null

</div>

# Parameters

`filename`  
Path to an existing Phar archive or to-be-created archive. The file name's extension must contain .phar.

`flags`  
Flags to pass to parent class `RecursiveDirectoryIterator`.

`alias`  
Alias with which this Phar archive should be referred to in calls to stream functionality.

# Errors/Exceptions

Throws `BadMethodCallException` if called twice, `UnexpectedValueException` if the phar archive can't be opened.

# Examples

<div class="example">

<div class="title">

A `Phar::__construct` example

</div>

```
       
<?php
try {
    $p = new Phar('/path/to/my.phar', FilesystemIterator::CURRENT_AS_FILEINFO | FilesystemIterator::KEY_AS_FILENAME,
                  'my.phar');
} catch (UnexpectedValueException $e) {
    die('Could not open my.phar');
} catch (BadMethodCallException $e) {
    echo 'technically, this cannot happen';
}
// this works now
echo file_get_contents('phar://my.phar/example.txt');
// and works as if we had typed
echo file_get_contents('phar:///path/to/my.phar/example.txt');
?>
      
     
```

</div>
