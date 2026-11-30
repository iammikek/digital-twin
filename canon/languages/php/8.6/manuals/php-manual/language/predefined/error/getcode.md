<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getCode

Gets the error code

# Description

    int Error::getCode()

Returns the error code.

# Parameters

# Return Values

Returns the error code as `int`

# Examples

<div class="example">

<div class="title">

`Error::getCode` example

</div>

```
<?php
try {
    throw new Error("Some error message", 30);
} catch(Error $e) {
    echo "The Error code is: " . $e->getCode();
}
?>

    
```

    The Error code is: 30

        

</div>

# See Also

Throwable::getCode
