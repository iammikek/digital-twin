<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/gettraceasstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getTraceAsString

Gets the stack trace as a string

# Description

    string Error::getTraceAsString()

Returns the stack trace as a string.

# Parameters

# Return Values

Returns the stack trace as a string.

# Examples

<div class="example">

<div class="title">

`Error::getTraceAsString` example

</div>

```
<?php
function test() {
    throw new Error;
}

try {
    test();
} catch(Error $e) {
    echo $e->getTraceAsString();
}
?>

    
```

    #0 /home/bjori/tmp/ex.php(7): test()
    #1 {main}

        

</div>

# See Also

Throwable::getTraceAsString
