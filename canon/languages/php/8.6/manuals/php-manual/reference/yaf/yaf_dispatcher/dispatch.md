<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/dispatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::dispatch

Dispatch a request

# Description

    Yaf_Response_Abstract Yaf_Dispatcher::dispatch(Yaf_Request_Abstract $request)

This method does the heavy work of the `Yaf_Dispatcher`. It takes a request object.

The dispatch process has three distinct events: Routing, Dispatching, Response Routing takes place exactly once, using the values in the request object when Yaf_Dispatcher::dispatch is called. Dispatching takes place in a loop; a request may either indicate multiple actions to dispatch, or the controller or a plugin may reset the request object to force additional actions to dispatch (see `Yaf_Plugin_Abstract`). When all is done, the `Yaf_Dispatcher` returns a response.

# Parameters

`request`  
A `Yaf_Request_Abstract` instance to dispatch.

# Return Values

The `Yaf_Response_Abstract` instance on success, `false` on failure, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::dispatch example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");
$app->bootstrap();

// Build a request pointing at ProductController::detailAction and
// dispatch it manually.
$request = new Yaf_Request_Http("/product/detail/id/42");

$response = Yaf_Dispatcher::getInstance()->dispatch($request);

if ($response instanceof Yaf_Response_Abstract) {
    $response->response();
}
?>

   
```

</div>

# See Also

Yaf_Application::run, `Yaf_Plugin_Abstract`
