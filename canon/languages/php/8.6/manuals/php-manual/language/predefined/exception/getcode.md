<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::getCode

Gets the Exception code

# Description

    int Exception::getCode()

Returns the Exception code.

# Parameters

# Return Values

Returns the exception code as `int` in `Exception` but possibly as other type in `Exception` descendants (for example as `string` in `PDOException`).

# Examples

<div class="example">

<div class="title">

`Exception::getCode` example

</div>

```
<?php
try {
    throw new Exception("Some error message", 30);
} catch(Exception $e) {
    echo "The exception code is: " . $e->getCode();
}
?>

    
```

    The exception code is: 30

        

</div>

# See Also

Throwable::getCode
