<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/environ.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::environ

Retrieve the environment

# Description

    string Yaf_Application::environ()

Retrieve the environment name of the application, which is defined by the [yaf.environ](#ini.yaf.environ) directive (or the `environ` constructor parameter), and defaults to `"product"`.

# Parameters

# Return Values

The environment name of the application.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::environ` example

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
print_r($application->environ());
?>

   
```

    product

       

</div>
