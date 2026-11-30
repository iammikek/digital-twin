<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_exception/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Exception::\_\_construct

Construct a Yaf exception

# Description

public

Yaf_Exception::\_\_construct

string

message

""

int

code

0

Constructs a new Yaf_Exception. The `code` carries the Yaf error code that identifies the type of failure, and is exposed via Exception::getCode.

# Parameters

`message`  
The exception message.

`code`  
The Yaf error code.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Exception::\_\_construct example

</div>

```
<?php
throw new Yaf_Exception(
    "Failed to find the controller 'Product'",
    YAF_ERR_NOTFOUND_CONTROLLER /* 516 */
);
?>

   
```

    PHP Fatal error:  Uncaught Yaf_Exception: Failed to find the controller 'Product' in /path/to/index.php:2

       

</div>

# See Also

Yaf_Exception

Yaf_Exception::getPrevious

Yaf_Exception_RouterFailed
