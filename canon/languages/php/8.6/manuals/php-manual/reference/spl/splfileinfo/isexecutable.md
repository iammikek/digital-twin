<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileinfo/isexecutable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileInfo::isExecutable

Tells if the file is executable

# Description

    bool SplFileInfo::isExecutable()

Checks if the file is executable.

# Parameters

# Return Values

Returns `true` if executable, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`SplFileInfo::isExecutable` example

</div>

```
<?php
$info = new SplFileInfo('/usr/bin/php');
var_dump($info->isExecutable()); 

$info = new SplFileInfo('/usr/bin');
var_dump($info->isExecutable());

$info = new SplFileInfo('foo');
var_dump($info->isExecutable());
?>

    
```

    bool(true)
    bool(true)
    bool(false)

        

</div>
