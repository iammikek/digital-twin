<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/getfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::getFile

Gets the file in which the exception was created

# Description

    string Exception::getFile()

Get the name of the file in which the exception was created.

# Parameters

# Return Values

Returns the filename in which the exception was created.

# Examples

<div class="example">

<div class="title">

`Exception::getFile` example

</div>

```
<?php
try {
    throw new Exception;
} catch(Exception $e) {
    echo $e->getFile();
}
?>

    
```

    /home/bjori/tmp/ex.php

        

</div>

# See Also

Throwable::getFile
