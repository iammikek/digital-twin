<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/clearlasterror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::clearLastError

Clear the last error info

# Description

    Yaf_Application Yaf_Application::clearLastError()

Clear the code and message of the last error, resetting them to `0` and an empty string. This is useful in error handlers, where a handled error should not be reported again.

# Parameters

# Return Values

Returns the `Yaf_Application` object itself on success, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::clearLastError` example

</div>

```
<?php
function error_handler($errno, $errstr, $errfile, $errline) {
   Yaf_Application::app()->clearLastError();
   var_dump(Yaf_Application::app()->getLastErrorNo());
}

$config = array(
 "application" => array(
   "directory" => "/tmp/notexists",
     "dispatcher" => array(
       "throwException" => 0, //trigger error instead of throwing an exception when an error occurs
      ),
  ),
);

$app = new Yaf_Application($config);
$app->getDispatcher()->setErrorHandler("error_handler", E_RECOVERABLE_ERROR);
$app->run();
?>

   
```

    int(0)

       

</div>

# See Also

Yaf_Application::getLastErrorNo, Yaf_Application::getLastErrorMsg
