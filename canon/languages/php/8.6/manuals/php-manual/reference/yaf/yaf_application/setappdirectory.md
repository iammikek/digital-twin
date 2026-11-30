<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/setappdirectory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::setAppDirectory

Change the application directory

# Description

    Yaf_Application Yaf_Application::setAppDirectory(string $directory)

Change the application directory, under which Yaf looks for controllers, views and modules. The new directory must be an absolute path.

# Parameters

`directory`  
The absolute path of the new application directory.

# Return Values

Returns the `Yaf_Application` object itself on success, `false` if `directory` is empty or not an absolute path, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Application::setAppDirectory example

</div>

```
<?php
$app = Yaf_Application::app();

/* returns the application itself on success, for chaining */
var_dump($app->setAppDirectory("/srv/legacy/mvc/app"));
var_dump($app->getAppDirectory());

/* an empty or relative path is rejected */
var_dump($app->setAppDirectory(""));
var_dump($app->setAppDirectory("relative/path"));
?>

   
```

    object(Yaf_Application)#1 (0) {
    }
    string(20) "/srv/legacy/mvc/app"
    bool(false)
    bool(false)

       

</div>

# See Also

Yaf_Application::getAppDirectory
