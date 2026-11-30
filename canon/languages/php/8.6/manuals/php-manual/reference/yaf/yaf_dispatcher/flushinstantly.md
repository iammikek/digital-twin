<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/flushinstantly.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::flushInstantly

Switch on/off the instant flushing

# Description

    Yaf_Dispatcher Yaf_Dispatcher::flushInstantly([bool $flag = null])

Switch on/off instant flushing. When enabled (the default), the response body is flushed to the client immediately once it is set by Yaf_Response_Abstract::setBody.

# Parameters

`flag`  
Whether to flush the response body instantly.

> [!NOTE]
> Since Yaf 2.2.0, if this parameter is not given, the current state is returned instead.

# Return Values

Returns the `Yaf_Dispatcher` object itself when `flag` is given, or a `bool` indicating the current state when it is not.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::flushInstantly example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

$dispatcher = Yaf_Dispatcher::getInstance();

// Do not flush the response body to the client as soon as it is set
$dispatcher->flushInstantly(false);

// Since Yaf 2.2.0, calling it without arguments queries the current state
var_dump($dispatcher->flushInstantly());

$app->run();
?>

   
```

    bool(false)

       

</div>

# See Also

Yaf_Dispatcher::returnResponse, Yaf_Response_Abstract::setBody
