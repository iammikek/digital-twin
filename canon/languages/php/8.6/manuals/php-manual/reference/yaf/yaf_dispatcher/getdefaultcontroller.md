<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getdefaultcontroller.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getDefaultController

Retrieve the default controller name

# Description

    string Yaf_Dispatcher::getDefaultController()

Get the default controller name, which is used when a controller name can not be extracted from the request URI. Defaults to `"Index"`.

# Parameters

# Return Values

The default controller name, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getDefaultController example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

var_dump(Yaf_Dispatcher::getInstance()->getDefaultController());
?>

   
```

    string(5) "Index"

       

</div>

# See Also

Yaf_Dispatcher::setDefaultController
