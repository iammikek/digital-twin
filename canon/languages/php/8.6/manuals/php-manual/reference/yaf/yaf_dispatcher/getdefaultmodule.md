<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/getdefaultmodule.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::getDefaultModule

Retrieve the default module name

# Description

    string Yaf_Dispatcher::getDefaultModule()

Get the default module name, which is used when a module name can not be extracted from the request URI. Defaults to `"Index"`.

# Parameters

# Return Values

The default module name, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::getDefaultModule example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

var_dump(Yaf_Dispatcher::getInstance()->getDefaultModule());
?>

   
```

    string(5) "Index"

       

</div>

# See Also

Yaf_Dispatcher::setDefaultModule
