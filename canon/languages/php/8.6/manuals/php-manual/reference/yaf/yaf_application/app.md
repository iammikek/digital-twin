<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/app.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::app

Retrieve an Application instance

# Description

    Yaf_Application Yaf_Application::app()

Retrieve the `Yaf_Application` instance. Alternatively, Yaf_Dispatcher::getApplication can also be used.

# Parameters

# Return Values

The `Yaf_Application` instance, or `null` if no application has been initialized yet.

# Examples

<div class="example">

<div class="title">

Yaf_Application::app example

</div>

```
<?php
/* index.php, the application entry */
$config = new Yaf_Config_Ini(__DIR__ . "/conf/application.ini", "product");
$application = new Yaf_Application($config);
$application->bootstrap()->run();
?>

   
```

</div>

<div class="example">

<div class="title">

Retrieving the application instance elsewhere

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        /* Yaf_Application::app() is an alias of getInstance() */
        $app = Yaf_Application::app();

        var_dump($app->environ());
        var_dump(Yaf_Application::getInstance() === $app);

        return false;
    }
}
?>

   
```

    string(7) "product"
    bool(true)

       

</div>

# See Also

Yaf_Dispatcher::getApplication
