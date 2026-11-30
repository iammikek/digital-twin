<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/getline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::getLine

Gets the line in which the exception was created

# Description

    int Exception::getLine()

Get line number where the exception was created.

# Parameters

# Return Values

Returns the line number where the exception was created.

# Examples

<div class="example">

<div class="title">

`Exception::getLine` example

</div>

```
<?php
try {
    throw new Exception("Some error message");
} catch(Exception $e) {
    echo "The exception was created on line: " . $e->getLine();
}
?>

    
```

    The exception was created on line: 3

        

</div>

# See Also

Throwable::getLine
