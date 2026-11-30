<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/gettraceasstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::getTraceAsString

Gets the stack trace as a string

# Description

    string Exception::getTraceAsString()

Returns the Exception stack trace as a string.

# Parameters

# Return Values

Returns the Exception stack trace as a string.

# Examples

<div class="example">

<div class="title">

`Exception::getTraceAsString` example

</div>

```
<?php
function test() {
    throw new Exception;
}

try {
    test();
} catch(Exception $e) {
    echo $e->getTraceAsString();
}
?>

    
```

    #0 /home/bjori/tmp/ex.php(7): test()
    #1 {main}

        

</div>

# See Also

Throwable::getTraceAsString
