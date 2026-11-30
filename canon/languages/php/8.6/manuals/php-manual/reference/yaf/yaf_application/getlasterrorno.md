<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/getlasterrorno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::getLastErrorNo

Get code of the last occurred error

# Description

    int Yaf_Application::getLastErrorNo()

Get the code of the last error that occurred during dispatching, one of the [YAF_ERR\_\*](#yaf.constants) constants.

# Parameters

# Return Values

The error code of the last occurred error, `0` if no error occurred yet, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::getLastErrorNo` example

</div>

```
<?php
function error_handler($errno, $errstr, $errfile, $errline) {
   var_dump(Yaf_Application::app()->getLastErrorNo());
   var_dump(Yaf_Application::app()->getLastErrorNo() == YAF_ERR_NOTFOUND_CONTROLLER);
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

    int(516)
    bool(true)

       

</div>
