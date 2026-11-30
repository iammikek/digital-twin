<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/getlasterrormsg.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::getLastErrorMsg

Get message of the last occurred error

# Description

    string Yaf_Application::getLastErrorMsg()

Get the message of the last error that occurred during dispatching.

# Parameters

# Return Values

The error message of the last occurred error, an empty string if no error occurred yet, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::getLastErrorMsg` example

</div>

```
<?php
function error_handler($errno, $errstr, $errfile, $errline) {
   var_dump(Yaf_Application::app()->getLastErrorMsg());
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

    string(69) "Could not find controller script /tmp/notexists/controllers/Index.php"

       

</div>

# See Also

Yaf_Application::getLastErrorNo, Yaf_Application::clearLastError
