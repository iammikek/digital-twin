<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/getlocalnamespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::getLocalNamespace

Retrieve registered namespaces

# Description

    array Yaf_Loader::getLocalNamespace()

Retrieve all registered local namespaces and their paths.

# Parameters

# Return Values

An array of the registered local namespaces, keyed by the namespace prefix, or an empty array if none are registered.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::getLocalNamespace example

</div>

```
<?php
$app    = new Yaf_Application(__DIR__ . "/conf/application.ini");
$loader = Yaf_Loader::getInstance();

$loader->registerLocalNamespace("Models");
$loader->registerLocalNamespace("Vendor", APPLICATION_PATH . "/library/Vendor");

print_r($loader->getLocalNamespace());
?>

   
```

    Array
    (
        [Models] => /var/www/shop/application/library
        [Vendor] => /var/www/shop/application/library/Vendor
    )

       

</div>

# See Also

Yaf_Loader::registerLocalNamespace

Yaf_Loader::clearLocalNamespace
