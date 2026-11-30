<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/getnamespacepath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::getNamespacePath

Retrieve the library path of a class

# Description

    string Yaf_Loader::getNamespacePath(string $class_name)

Retrieve the library directory a class would be looked up in.

# Parameters

`class_name`  
The class name whose library directory is requested.

# Return Values

The local library directory if the class belongs to a registered local namespace, otherwise the global library directory (falling back to the local one when the global one is not set).

# Examples

<div class="example">

<div class="title">

Yaf_Loader::getNamespacePath example

</div>

```
<?php
$app    = new Yaf_Application(__DIR__ . "/conf/application.ini");
$loader = Yaf_Loader::getInstance();

$loader->registerLocalNamespace("Models");
$loader->setLibraryPath("/usr/local/share/yaf/library", true);

/* "Models" is a registered local namespace */
echo $loader->getNamespacePath("Models_Product"), PHP_EOL;

/* other classes fall back to the global library directory */
echo $loader->getNamespacePath("Vendor_Payment"), PHP_EOL;
?>

   
```

    /var/www/shop/application/library
    /usr/local/share/yaf/library

       

</div>

# See Also

Yaf_Loader::isLocalName

Yaf_Loader::getLibraryPath
