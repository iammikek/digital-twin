<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_exception/getprevious.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Exception::getPrevious

Retrieve the previous exception

# Description

    Throwable Yaf_Exception::getPrevious()

This method is inherited from the base Throwable hierarchy and returns the exception that was chained as the previous one, if any.

# Parameters

# Return Values

Returns the previous Throwable if available, `null` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Exception::getPrevious example

</div>

```
<?php
try {
    $previous = new RuntimeException("Failed to open view script", 1024);
    throw new Yaf_Exception(
        "Failed to dispatch the request",
        YAF_ERR_DISPATCH_FAILED,
        $previous
    );
} catch (Yaf_Exception $e) {
    var_dump($e->getCode());
    $prev = $e->getPrevious();
    var_dump(get_class($prev));
    var_dump($prev->getMessage());
    var_dump($prev->getCode());
}
?>

   
```

    int(514)
    string(16) "RuntimeException"
    string(26) "Failed to open view script"
    int(1024)

       

</div>

# See Also

Yaf_Exception::\_\_construct

Yaf_Exception
