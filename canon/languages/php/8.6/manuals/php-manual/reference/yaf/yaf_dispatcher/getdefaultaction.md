<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getdefaultaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getDefaultAction

Retrieve the default action name

# Description

    string Yaf_Dispatcher::getDefaultAction()

Get the default action name, which is used when an action name can not be extracted from the request URI. Defaults to `"index"`.

# Parameters

# Return Values

The default action name, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getDefaultAction example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

$dispatcher = Yaf_Dispatcher::getInstance();

var_dump($dispatcher->getDefaultAction());

$dispatcher->setDefaultAction("main");
var_dump($dispatcher->getDefaultAction());
?>

   
```

    string(5) "index"
    string(4) "main"

       

</div>

# See Also

Yaf_Dispatcher::setDefaultAction
