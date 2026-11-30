<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/gettrace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getTrace

Gets the stack trace

# Description

    array Error::getTrace()

Returns the stack trace.

# Parameters

# Return Values

Returns the stack trace as an `array`.

# Examples

<div class="example">

<div class="title">

`Error::getTrace` example

</div>

```
<?php
function test() {
 throw new Error;
}

try {
 test();
} catch(Error $e) {
 var_dump($e->getTrace());
}
?>

    
```

    array(1) {
      [0]=>
      array(4) {
        ["file"]=>
        string(22) "/home/bjori/tmp/ex.php"
        ["line"]=>
        int(7)
        ["function"]=>
        string(4) "test"
        ["args"]=>
        array(0) {
        }
      }
    }

        

</div>

# See Also

Throwable::getTrace
