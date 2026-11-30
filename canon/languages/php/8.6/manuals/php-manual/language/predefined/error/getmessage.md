<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/getmessage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getMessage

Gets the error message

# Description

    string Error::getMessage()

Returns the error message.

# Parameters

# Return Values

Returns the error message as a string.

# Examples

<div class="example">

<div class="title">

`Error::getMessage` example

</div>

```
<?php
try {
    throw new Error("Some error message");
} catch(Error $e) {
    echo $e->getMessage();
}
?>

    
```

    Some error message

        

</div>

# See Also

Throwable::getMessage
