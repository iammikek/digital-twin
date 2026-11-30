<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/setdefaultaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::setDefaultAction

Change default action name

# Description

    Yaf_Dispatcher Yaf_Dispatcher::setDefaultAction(string $action)

Change the action name which is used when an action name can not be extracted from the request URI. The name is normalized to lowercase.

# Parameters

`action`  
The name of the action.

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `false` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::setDefaultAction example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

// Requests without an action part are now routed to "main" instead of
// "index", e.g. /user maps to UserController::mainAction
Yaf_Dispatcher::getInstance()->setDefaultAction("main");

$app->run();
?>

   
```

</div>

# See Also

Yaf_Dispatcher::setDefaultModule, Yaf_Dispatcher::setDefaultController, Yaf_Dispatcher::getDefaultAction
