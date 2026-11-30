<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/getmodules.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::getModules

Get defined module names

# Description

    array Yaf_Application::getModules()

Get the module names defined in the [application.modules](#configuration.yaf.modules) configuration entry. If none is defined, there will always be a single module named `"Index"`.

# Parameters

# Return Values

An array of module names, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::getModules` example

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
print_r($application->getModules());
?>

   
```

    Array
    (
        [0] => Index
    )

       

</div>
