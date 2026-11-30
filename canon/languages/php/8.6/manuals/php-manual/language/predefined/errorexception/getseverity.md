<!-- Source: PHP Documentation, php/doc-en, language/predefined/errorexception/getseverity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ErrorException::getSeverity

Gets the exception severity

# Description

    int ErrorException::getSeverity()

Returns the severity of the exception.

# Parameters

# Return Values

Returns the severity level of the exception.

# Examples

<div class="example">

<div class="title">

`ErrorException::getSeverity` example

</div>

```
<?php
try {
    throw new ErrorException("Exception message", 0, E_USER_ERROR);
} catch(ErrorException $e) {
    echo "This exception severity is: " . $e->getSeverity();
    var_dump($e->getSeverity() === E_USER_ERROR);
}
?>

    
```

    This exception severity is: 256
    bool(true)

        

</div>
