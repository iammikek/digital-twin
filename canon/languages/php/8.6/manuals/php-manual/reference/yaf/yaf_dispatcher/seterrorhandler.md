<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/seterrorhandler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::setErrorHandler

Set error handler

# Description

    Yaf_Dispatcher Yaf_Dispatcher::setErrorHandler(mixed $callback, [int $error_types = 0])

Set an error handler for Yaf. When [application.dispatcher.throwException](#configuration.yaf.dispatcher.throwexception) is off, Yaf triggers catchable errors when unexpected errors occur.

This method is a wrapper of `set_error_handler`; the handler is called whenever such an error is raised.

# Parameters

`callback`  
A callable callback, with the same semantics as the callback passed to `set_error_handler`.

`error_types`  
The error types to handle, same as the `error_levels` parameter of `set_error_handler`. Defaults to handling all error types.

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, `false` if calling `set_error_handler` failed, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::setErrorHandler example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

Yaf_Dispatcher::getInstance()->setErrorHandler(function ($errno, $errstr) {
    // Route errors to ErrorController::errorAction
    $request = Yaf_Dispatcher::getInstance()->getRequest();
    $request->setControllerName("Error");
    $request->setActionName("error");
});

$app->run();
?>

   
```

</div>

# See Also

Yaf_Dispatcher::throwException, Yaf_Application::getLastErrorNo, Yaf_Application::getLastErrorMsg
