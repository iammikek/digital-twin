<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/clearlocalnamespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::clearLocalNamespace

Clear registered namespaces

# Description

    bool Yaf_Loader::clearLocalNamespace()

Clear all registered local namespaces.

# Parameters

# Return Values

Returns `true` on success.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::clearLocalNamespace example

</div>

```
<?php
$app    = new Yaf_Application(__DIR__ . "/conf/application.ini");
$loader = Yaf_Loader::getInstance();

$loader->registerLocalNamespace(array("Models", "Services"));
var_dump(count($loader->getLocalNamespace()));

$loader->clearLocalNamespace();
var_dump(count($loader->getLocalNamespace()));
?>

   
```

    int(2)
    int(0)

       

</div>

# See Also

Yaf_Loader::registerLocalNamespace

Yaf_Loader::getLocalNamespace
