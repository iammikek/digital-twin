<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/getnamespaces.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::getNamespaces

Alias of getLocalNamespace

# Description

    array Yaf_Loader::getNamespaces()

Alias of Yaf_Loader::getLocalNamespace.

# Parameters

# Return Values

An array of the registered local namespaces, keyed by the namespace prefix, or an empty array if none are registered.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::getNamespaces example

</div>

```
<?php
$app    = new Yaf_Application(__DIR__ . "/conf/application.ini");
$loader = Yaf_Loader::getInstance();
$loader->registerLocalNamespace(array("Models", "Services"));

/* getNamespaces() is an alias of getLocalNamespace() */
var_dump($loader->getNamespaces() === $loader->getLocalNamespace());
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Loader::getLocalNamespace
