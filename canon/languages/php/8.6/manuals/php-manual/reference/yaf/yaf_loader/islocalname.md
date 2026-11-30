<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/islocalname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::isLocalName

Whether a class is local

# Description

    bool Yaf_Loader::isLocalName(string $class_name)

Determine whether a class name should be looked up in the local library directory, i.e. whether its prefix belongs to a registered local namespace.

# Parameters

`class_name`  
The class name to check.

# Return Values

Returns `true` if the class name belongs to a registered local namespace, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::isLocalName example

</div>

```
<?php
$app    = new Yaf_Application(__DIR__ . "/conf/application.ini");
$loader = Yaf_Loader::getInstance();
$loader->registerLocalNamespace(array("Models", "Services"));

var_dump($loader->isLocalName("Models_Product"));
var_dump($loader->isLocalName("Vendor_Session"));
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Loader::registerLocalNamespace

Yaf_Loader::getNamespacePath
