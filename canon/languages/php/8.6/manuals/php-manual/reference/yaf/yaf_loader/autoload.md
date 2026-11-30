<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/autoload.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::autoload

Autoload a class

# Description

    bool Yaf_Loader::autoload(string $class_name)

Load a class by its name. The class name is converted to a file path: underscores and namespace separators become directory separators.

MVC classes (classes whose names contain `_Controller`, `_Action` or `_Plugin`) are looked up under the application directory, while other classes are looked up in the library directories: the local library for locally registered class prefixes, otherwise the global library.

# Parameters

`class_name`  
The class name to load.

# Return Values

Returns `true` on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::autoload example

</div>

```
<?php
/*
 * autoload() is normally invoked implicitly by the engine
 * whenever an undefined class is referenced, but it can also
 * be called explicitly to force loading of a class file.
 */
$loader = Yaf_Loader::getInstance("/var/www/shop/application/library");

/* looks up /var/www/shop/application/library/Catalog/PriceService.php */
$loader->autoload("Catalog_PriceService");

/* MVC classes are looked up under the application directory */
$loader->autoload("ProductController");
?>

   
```

</div>

# See Also

Yaf_Loader::import

Yaf_Loader::registerLocalNamespace
