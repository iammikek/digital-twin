<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarexception/isusingexceptions.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarException::isUsingExceptions

Check whether error handling with exceptions is in use

# Description

    bool RarException::isUsingExceptions()

Checks whether the RAR functions will emit warnings and return error values or whether they will throw exceptions in most of the circumstances (does not include some programmatic errors such as passing the wrong type of arguments).

# Parameters

# Return Values

Returns `true` if exceptions are being used, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`RarException::isUsingExceptions` example

</div>

```
<?php
//The default is not to use exceptions
var_dump(RarException::isUsingExceptions());
?>

   
```

    bool(false)

       

</div>

# See Also

RarException::setUsingExceptions
