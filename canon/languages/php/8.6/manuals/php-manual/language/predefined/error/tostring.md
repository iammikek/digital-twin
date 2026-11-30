<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::\_\_toString

String representation of the error

# Description

    string Error::__toString()

Returns the `string` representation of the error.

# Parameters

# Return Values

Returns the `string` representation of the error.

# Examples

<div class="example">

<div class="title">

`Error::__toString` example

</div>

```
<?php
try {
    throw new Error("Some error message");
} catch(Error $e) {
    echo $e;
}
?>

    
```

    Error: Some error message in /home/bjori/tmp/ex.php:3
    Stack trace:
    #0 {main}

        

</div>

# See Also

Throwable::\_\_toString
