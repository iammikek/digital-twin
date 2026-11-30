<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/getfilename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::getFilename

Gets the filename

# Description

    string SplFileInfo::getFilename()

Gets the filename without any path information.

# Parameters

# Return Values

The filename.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::getFilename` example

</div>

```
<?php
$info = new SplFileInfo('foo.txt');
var_dump($info->getFilename());

$info = new SplFileInfo('/path/to/foo.txt');
var_dump($info->getFilename());

$info = new SplFileInfo('http://www.php.net/');
var_dump($info->getFilename());

$info = new SplFileInfo('http://www.php.net/svn.php');
var_dump($info->getFilename());
?>

    
```

    string(7) "foo.txt"
    string(7) "foo.txt"
    string(11) "www.php.net"
    string(7) "svn.php"

        

</div>

# See Also

SplFileInfo::getBasename
