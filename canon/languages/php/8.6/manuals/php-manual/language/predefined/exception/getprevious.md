<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/getprevious.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::getPrevious

Returns previous Throwable

# Description

    Throwable Exception::getPrevious()

Returns previous `Throwable` (which had been passed as the third parameter of Exception::\_\_construct).

# Parameters

# Return Values

Returns the previous `Throwable` if available or `null` otherwise.

# Examples

<div class="example">

<div class="title">

Exception::getPrevious example

</div>

Looping over, and printing out, exception trace.

```
<?php
class MyCustomException extends Exception {}

function doStuff() {
    try {
        throw new InvalidArgumentException("You are doing it wrong!", 112);
    } catch(Exception $e) {
        throw new MyCustomException("Something happened", 911, $e);
    }
}


try {
    doStuff();
} catch(Exception $e) {
    do {
        printf("%s:%d %s (%d) [%s]\n", $e->getFile(), $e->getLine(), $e->getMessage(), $e->getCode(), get_class($e));
    } while($e = $e->getPrevious());
}
?>

    
```

    /home/bjori/ex.php:8 Something happened (911) [MyCustomException]
    /home/bjori/ex.php:6 You are doing it wrong! (112) [InvalidArgumentException]

        

</div>

# See Also

Throwable::getPrevious
