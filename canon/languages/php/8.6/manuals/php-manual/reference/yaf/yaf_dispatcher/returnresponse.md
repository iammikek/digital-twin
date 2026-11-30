<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/returnresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::returnResponse

Switch on/off returning the response

# Description

    Yaf_Dispatcher Yaf_Dispatcher::returnResponse([bool $flag = false])

Switch whether Yaf_Application::run returns the response object instead of sending it to the client directly. When enabled, `$response = $app->run()` gives you the `Yaf_Response_Abstract` instance so it can be further manipulated. Available since Yaf 3.2.2.

# Parameters

`flag`  
Whether to return the response instead of sending it.

> [!NOTE]
> If this parameter is not given, the current state is returned instead.

# Return Values

Returns the `Yaf_Dispatcher` object itself when `flag` is given, or a `bool` indicating the current state when it is not.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::returnResponse example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

Yaf_Dispatcher::getInstance()->returnResponse(true);

// $app->run() now returns the response instead of flushing it
$response = $app->run();

$response->setHeader("X-Generator", "Yaf");
$response->response();
?>

   
```

</div>

# See Also

Yaf_Application::run, `Yaf_Response_Abstract`
