<!-- Source: PHP Documentation, php/doc-en, reference/phar/Phar/offsetExists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Phar::offsetExists

Determines whether a file exists in the phar

# Description

    bool Phar::offsetExists(string $localName)

This is an implementation of the ArrayAccess interface allowing direct manipulation of the contents of a Phar archive using array access brackets.

offsetExists() is called whenever `isset` is called.

# Parameters

`localName`  
The filename (relative path) to look for in a Phar.

# Return Values

Returns `true` if the file exists within the phar, or `false` if not.

# Examples

<div class="example">

<div class="title">

A `Phar::offsetExists` example

</div>

```
<?php
$p = new Phar(dirname(__FILE__) . '/my.phar', 0, 'my.phar');
$p['firstfile.txt'] = 'first file';
$p['secondfile.txt'] = 'second file';
// the next set of lines call offsetExists() indirectly
var_dump(isset($p['firstfile.txt']));
var_dump(isset($p['nothere.txt']));
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

`Phar::offsetGet`, `Phar::offsetSet`, `Phar::offsetUnset`
