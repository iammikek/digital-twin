<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getapplication.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getApplication

Retrieve the application

# Description

    Yaf_Application Yaf_Dispatcher::getApplication()

Retrieve the `Yaf_Application` instance. Same as Yaf_Application::app.

# Parameters

# Return Values

The `Yaf_Application` instance, or `null` if no application has been initialized yet.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getApplication example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

var_dump(Yaf_Dispatcher::getInstance()->getApplication() === Yaf_Application::app());
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Application::app
