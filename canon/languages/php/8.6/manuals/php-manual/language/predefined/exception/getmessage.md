<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/getmessage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::getMessage

Gets the Exception message

# Description

    string Exception::getMessage()

Returns the Exception message.

# Parameters

# Return Values

Returns the Exception message as a string.

# Examples

<div class="example">

<div class="title">

`Exception::getMessage` example

</div>

```
<?php
try {
    throw new Exception("Some error message");
} catch(Exception $e) {
    echo $e->getMessage();
}
?>

    
```

    Some error message

        

</div>

# See Also

Throwable::getMessage
