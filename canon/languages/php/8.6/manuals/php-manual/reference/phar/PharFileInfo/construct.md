<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharFileInfo/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharFileInfo::\_\_construct

Construct a Phar entry object

# Description

<div data-wrapper="1" role="PharFileInfo">

public

</div>

<div data-wrapper="1" role="PharFileInfo">

PharFileInfo::\_\_construct

</div>

<div data-wrapper="1" role="PharFileInfo">

string

</div>

<div data-wrapper="1" role="PharFileInfo">

filename

</div>

This should not be called directly. Instead, a PharFileInfo object is initialized by calling `Phar::offsetGet` through array access.

# Parameters

`filename`  
The full url to retrieve a file. If you wish to retrieve the information for the file `my/file.php` from the phar `boo.phar`, the entry should be `phar://boo.phar/my/file.php`.

# Errors/Exceptions

Throws `BadMethodCallException` if [\_\_construct()](#object.construct) is called twice. Throws `UnexpectedValueException` if the phar URL requested is malformed, the requested phar cannot be opened, or the file can't be found within the phar.

# Examples

<div class="example">

<div class="title">

A `PharFileInfo::__construct` example

</div>

```
<?php
try {
    $p = new Phar('/path/to/my.phar', 0, 'my.phar');
    $p['testfile.txt'] = "hi\nthere\ndude";
    $file = $p['testfile.txt'];
    foreach ($file as $line => $text) {
        echo "line number $line: $text";
    }
    // this also works
    $file = new PharFileInfo('phar:///path/to/my.phar/testfile.txt');
    foreach ($file as $line => $text) {
        echo "line number $line: $text";
    }
} catch (Exception $e) {
    echo 'Phar operations failed: ', $e;
}
?>

    
```

    line number 1: hi
    line number 2: there
    line number 3: dude
    line number 1: hi
    line number 2: there
    line number 3: dude

        

</div>
