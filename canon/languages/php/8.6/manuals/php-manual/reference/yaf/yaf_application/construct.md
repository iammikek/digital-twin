<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::\_\_construct

Yaf_Application constructor

# Description

public

Yaf_Application::\_\_construct

string

array

config

string

null

environ

null

Instantiate a `Yaf_Application`. The constructor also initializes the singleton application, the `Yaf_Loader` and the `Yaf_Dispatcher`, so it must be called before any of those are used.

# Parameters

`config`  
An INI configuration file path, or a configuration array.

If it is an INI configuration file, there should be a section named as the one defined by [yaf.environ](#ini.yaf.environ), which is `"product"` by default.

The application configuration entries (and their default values) are documented in [Application Configuration](#yaf.appconfig):

<div class="example">

<div class="title">

An ini config file example

</div>

```
[product]
;this one should always be defined, and has no default value
application.directory=APPLICATION_PATH

;following configs have default values, you may not need to define them
application.library = APPLICATION_PATH . "/library"
application.dispatcher.throwException=1
application.dispatcher.catchException=1

application.baseUri=""

;the php script ext name
application.ext=php

;the view template ext name
application.view.ext=phtml

application.dispatcher.defaultModule=Index
application.dispatcher.defaultController=Index
application.dispatcher.defaultAction=index

;defined modules
application.modules=Index

       
```

</div>

`environ`  
Which section will be loaded as the final configuration. If it is not given, the value of the [yaf.environ](#ini.yaf.environ) directive is used.

# Errors/Exceptions

Throws a Yaf_Exception_StartupError exception (or triggers a `YAF_ERR_STARTUP_FAILED` error, when Yaf_Dispatcher::throwException is off) if a `Yaf_Application` has already been instantiated, or if the configuration is invalid.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::__construct` example

</div>

```
<?php
defined('APPLICATION_PATH')                  // APPLICATION_PATH will be used in the ini config file
    || define('APPLICATION_PATH', __DIR__);

$application = new Yaf_Application(APPLICATION_PATH.'/conf/application.ini');
$application->bootstrap()->run();
?>

   
```

</div>

<div class="example">

<div class="title">

`Yaf_Application::__construct` example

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
$application->bootstrap()->run();
?>

   
```

</div>

# See Also

`Yaf_Config_Ini`, [Application Configuration](#yaf.appconfig)
