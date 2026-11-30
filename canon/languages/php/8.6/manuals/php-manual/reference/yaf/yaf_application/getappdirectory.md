<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/getappdirectory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::getAppDirectory

Get the application directory

# Description

    string Yaf_Application::getAppDirectory()

Get the application directory, under which Yaf looks for controllers, views and modules. It is set by the `application.directory` configuration entry, or by Yaf_Application::setAppDirectory.

# Parameters

# Return Values

The absolute path of the application directory, or `null` if the application is not properly initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Application::getAppDirectory example

</div>

```
<?php
/* conf/application.ini:
   application.directory = APPLICATION_PATH "/application"
*/
$app = new Yaf_Application(
    new Yaf_Config_Ini(APPLICATION_PATH . "/conf/application.ini", "product")
);

var_dump($app->getAppDirectory());
var_dump(Yaf_Application::app()->getAppDirectory());
?>

   
```

    string(31) "/var/www/html/myapp/application"
    string(31) "/var/www/html/myapp/application"

       

</div>

# See Also

Yaf_Application::setAppDirectory
