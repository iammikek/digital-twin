<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/getline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getLine

Gets the line in which the error occurred

# Description

    int Error::getLine()

Get line number where the error occurred.

# Parameters

# Return Values

Returns the line number where the error occurred.

# Examples

<div class="example">

<div class="title">

`Error::getLine` example

</div>

```
<?php
try {
    throw new Error("Some error message");
} catch(Error $e) {
    echo "The error was created on line: " . $e->getLine();
}
?>

    
```

    The error was created on line: 3

        

</div>

# See Also

Throwable::getLine
