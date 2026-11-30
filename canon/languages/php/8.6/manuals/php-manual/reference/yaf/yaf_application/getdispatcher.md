<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/getdispatcher.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::getDispatcher

Get Yaf_Dispatcher instance

# Description

    Yaf_Dispatcher Yaf_Application::getDispatcher()

Retrieve the `Yaf_Dispatcher` instance used by this application.

# Parameters

# Return Values

The `Yaf_Dispatcher` instance, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::getDispatcher` example

</div>

```
<?php
$config = array(
    "application" => array(
        "directory" => realpath(dirname(__FILE__)) . "/application",
    ),
);

/** Yaf_Application */
$application = new Yaf_Application($config);
print_r($application->getDispatcher());
?>

   
```

    Yaf_Dispatcher Object
    (
        [_router:protected] => Yaf_Router Object
            (
                [_routes:protected] => Array
                    (
                        [_default] => Yaf_Route_Static Object
                            (
                            )

                    )

                [_current:protected] => 
            )

        [_view:protected] => 
        [_request:protected] => Yaf_Request_Http Object
            (
                [method] => Cli
            )

        [_plugins:protected] => Array
            (
            )

        [_auto_render:protected] => 1
        [_return_response:protected] => 
        [_instantly_flush:protected] => 1
        [_default_module:protected] => Index
        [_default_controller:protected] => Index
        [_default_action:protected] => index
    )

       

</div>
