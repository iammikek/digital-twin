<!-- Source: PHP Documentation, php/doc-en, reference/spl/spltempfileobject/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplTempFileObject::\_\_construct

Construct a new temporary file object

# Description

<div data-wrapper="1" role="SplTempFileObject">

public

</div>

<div data-wrapper="1" role="SplTempFileObject">

SplTempFileObject::\_\_construct

</div>

<div data-wrapper="1" role="SplTempFileObject">

int

</div>

<div data-wrapper="1" role="SplTempFileObject">

maxMemory

</div>

<div data-wrapper="1" role="SplTempFileObject">

2 \* 1024 \* 1024

</div>

Construct a new temporary file object.

# Parameters

`maxMemory`  
The maximum amount of memory (in bytes, default is 2 MB) for the temporary file to use. If the temporary file exceeds this size, it will be moved to a file in the system's temp directory.

If `maxMemory` is negative, only memory will be used. If `maxMemory` is zero, no memory will be used.

# Errors/Exceptions

Throws a `RuntimeException` if an error occurs.

# Examples

<div class="example">

<div class="title">

SplTempFileObject example

</div>

This example writes a temporary file in memory which can be written to and read from.

```
<?php
$temp = new SplTempFileObject();
$temp->fwrite("This is the first line\n");
$temp->fwrite("And this is the second.\n");
echo "Written " . $temp->ftell() . " bytes to temporary file.\n\n";

// Rewind and read what was written
$temp->rewind();
foreach ($temp as $line) {
    echo $line;
}
?>

    
```

    Written 47 bytes to temporary file.

    This is the first line
    And this is the second.

        

</div>

# See Also

`SplFileObject`, [PHP input/output streams](#wrappers.php) (for `php://temp` and `php://memory`)
