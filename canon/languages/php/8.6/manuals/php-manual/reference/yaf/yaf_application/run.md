<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/run.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::run

Start Yaf_Application

# Description

    Yaf_Response_Abstract Yaf_Application::run()

Run a `Yaf_Application`, let the `Yaf_Application` accept a request, route this request, dispatch to controller/action and render a response. Finally, return the response to the client.

# Parameters

# Return Values

Returns the `Yaf_Response_Abstract` object on success, or `false` on failure (for instance if the application is already running).

# Errors/Exceptions

Triggers a `YAF_ERR_STARTUP_FAILED` error if the application was already started.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::run` example

</div>

```
<?php
defined('APPLICATION_PATH')
    || define('APPLICATION_PATH', __DIR__);

$application = new Yaf_Application(APPLICATION_PATH.'/conf/application.ini');
$application->bootstrap()->run();
?>

   
```

</div>

# See Also

Yaf_Application::bootstrap, Yaf_Dispatcher::dispatch
