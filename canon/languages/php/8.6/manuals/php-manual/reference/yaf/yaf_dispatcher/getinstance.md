<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getinstance.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getInstance

Retrieve the dispatcher instance

# Description

    Yaf_Dispatcher Yaf_Dispatcher::getInstance()

Retrieve the single `Yaf_Dispatcher` instance.

# Parameters

# Return Values

The `Yaf_Dispatcher` instance, or `null` if no `Yaf_Application` has been initialized yet.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getInstance example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

$dispatcher = Yaf_Dispatcher::getInstance();

var_dump($dispatcher === Yaf_Dispatcher::getInstance());
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Application::getDispatcher
