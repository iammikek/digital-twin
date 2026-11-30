<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/getfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getFile

Gets the file in which the error occurred

# Description

    string Error::getFile()

Get the name of the file the error occurred.

# Parameters

# Return Values

Returns the filename in which the error occurred.

# Examples

<div class="example">

<div class="title">

`Error::getFile` example

</div>

```
<?php
try {
    throw new Error;
} catch(Error $e) {
    echo $e->getFile();
}
?>

    
```

    /home/bjori/tmp/ex.php

        

</div>

# See Also

Throwable::getFile
