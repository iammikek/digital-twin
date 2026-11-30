<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::\_\_toString

String representation of the exception

# Description

    string Exception::__toString()

Returns the `string` representation of the exception.

# Parameters

# Return Values

Returns the `string` representation of the exception.

# Examples

<div class="example">

<div class="title">

`Exception::__toString` example

</div>

```
<?php
try {
    throw new Exception("Some error message");
} catch(Exception $e) {
    echo $e;
}
?>

    
```

    exception 'Exception' with message 'Some error message' in /home/bjori/tmp/ex.php:3
    Stack trace:
    #0 {main}

        

</div>

# See Also

Throwable::\_\_toString
