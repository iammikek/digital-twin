<!-- Source: PHP Documentation, php/doc-en, language/predefined/error/getprevious.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Error::getPrevious

Returns previous Throwable

# Description

    Throwable Error::getPrevious()

Returns previous Throwable (the third parameter of Error::\_\_construct).

# Parameters

# Return Values

Returns the previous `Throwable` if available or `null` otherwise.

# Examples

<div class="example">

<div class="title">

Error::getPrevious example

</div>

Looping over, and printing out, error trace.

```
<?php
class MyCustomError extends Error {}

function doStuff() {
    try {
        throw new TypeError("You are doing it wrong!", 112);
    } catch(Error $e) {
        throw new MyCustomError("Something happened", 911, $e);
    }
}


try {
    doStuff();
} catch(Error $e) {
    do {
        printf("%s:%d %s (%d) [%s]\n", $e->getFile(), $e->getLine(), $e->getMessage(), $e->getCode(), get_class($e));
    } while($e = $e->getPrevious());
}
?>

    
```

    /home/bjori/ex.php:8 Something happened (911) [MyCustomError]
    /home/bjori/ex.php:6 You are doing it wrong! (112) [TypeError]

        

</div>

# See Also

Throwable::getPrevious
