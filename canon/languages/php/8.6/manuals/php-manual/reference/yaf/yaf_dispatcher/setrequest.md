<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/setrequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::setRequest

Set the request object

# Description

    Yaf_Dispatcher Yaf_Dispatcher::setRequest(Yaf_Request_Abstract $request)

Set the request object used by the dispatcher. This allows using a custom request implementation instead of the built-in `Yaf_Request_Http` or `Yaf_Request_Simple`.

# Parameters

`request`  
A `Yaf_Request_Abstract` instance.

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::setRequest example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

// Run the application from a cron job:
// $ php cron.php index/index/cleanup
$request = new Yaf_Request_Simple("CLI");

Yaf_Dispatcher::getInstance()->setRequest($request);

$app->run();
?>

   
```

</div>

# See Also

Yaf_Dispatcher::getRequest, `Yaf_Request_Abstract`
