<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::\_\_construct

Construct a new SplFileInfo object

# Description

<div data-wrapper="1" role="SplFileInfo">

public

</div>

<div data-wrapper="1" role="SplFileInfo">

SplFileInfo::\_\_construct

</div>

<div data-wrapper="1" role="SplFileInfo">

string

</div>

<div data-wrapper="1" role="SplFileInfo">

filename

</div>

Creates a new SplFileInfo object for the file_name specified. The file does not need to exist, or be readable.

# Parameters

`filename`  
Path to the file.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::__construct` example

</div>

```
<?php
$info = new SplFileInfo('example.php');
if ($info->isFile()) {
    echo $info->getRealPath();
}
?>

    
```

</div>
