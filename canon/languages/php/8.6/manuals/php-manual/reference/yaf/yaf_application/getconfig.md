<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/getconfig.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::getConfig

Retrieve the config instance

# Description

    Yaf_Config_Abstract Yaf_Application::getConfig()

Retrieve the `Yaf_Config_Abstract` instance holding the application configuration passed to the constructor.

# Parameters

# Return Values

A `Yaf_Config_Abstract` instance (a `Yaf_Config_Simple` object when an array is passed to the constructor, a `Yaf_Config_Ini` object when an INI file is passed), or `null` on failure.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::getConfig` example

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
print_r($application->getConfig());
?>

   
```

    Yaf_Config_Simple Object
    (
        [_config:protected] => Array
            (
                [application] => Array
                    (
                        [directory] => /home/laruence/local/www/htdocs/application
                    )

            )

        [_readonly:protected] => 1
    )

       

</div>
