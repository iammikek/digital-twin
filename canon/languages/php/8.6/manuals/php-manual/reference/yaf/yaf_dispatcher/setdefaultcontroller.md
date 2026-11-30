<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/setdefaultcontroller.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::setDefaultController

Change default controller name

# Description

    Yaf_Dispatcher Yaf_Dispatcher::setDefaultController(string $controller)

Change the controller name which is used when a controller name can not be extracted from the request URI. The name is normalized to capitalize the first letter.

# Parameters

`controller`  
The name of the controller.

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `false` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::setDefaultController example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

// Requests without a controller part now go to HomeController, the name
// is normalized to capitalize the first letter
Yaf_Dispatcher::getInstance()->setDefaultController("home");

$app->run();
?>

   
```

</div>

# See Also

Yaf_Dispatcher::setDefaultModule, Yaf_Dispatcher::setDefaultAction, Yaf_Dispatcher::getDefaultController
