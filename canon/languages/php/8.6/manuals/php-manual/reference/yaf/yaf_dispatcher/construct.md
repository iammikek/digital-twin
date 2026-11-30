<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::\_\_construct

Yaf_Dispatcher constructor

# Description

private

Yaf_Dispatcher::\_\_construct

`Yaf_Dispatcher` implements the singleton pattern, so the constructor is private. Use Yaf_Dispatcher::getInstance to retrieve the dispatcher instance, which is created by `Yaf_Application`.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

`Yaf_Dispatcher` is a singleton

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

// Yaf_Dispatcher implements the singleton pattern, so its constructor is
// private. Retrieve the instance with Yaf_Dispatcher::getInstance()
// instead of calling `new`.
$dispatcher = Yaf_Dispatcher::getInstance();

var_dump($dispatcher instanceof Yaf_Dispatcher);
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Dispatcher::getInstance, Yaf_Application::getDispatcher
