<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::\_\_toString

Returns the path to the file as a string

# Description

    string SplFileInfo::__toString()

This method will return the file name of the referenced file.

# Parameters

# Return Values

Returns the path to the file.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::__toString` example

</div>

```
<?php
$info = new SplFileInfo('foo');
var_dump($info->__toString());
echo $info.PHP_EOL;

$info = new SplFileInfo('/usr/bin/php');
var_dump($info->__toString());
echo $info.PHP_EOL;
?>

    
```

    string(3) "foo"
    foo
    string(12) "/usr/bin/php"
    /usr/bin/php 

        

</div>
