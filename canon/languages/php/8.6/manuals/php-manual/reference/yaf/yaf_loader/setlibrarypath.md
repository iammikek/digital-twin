<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/setlibrarypath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::setLibraryPath

Change the library path

# Description

    Yaf_Loader Yaf_Loader::setLibraryPath(string $library_path, [bool $is_global = false])

Change the library directory.

# Parameters

`library_path`  
The new library directory.

`is_global`  
Whether to change the global library directory instead of the local one.

# Return Values

Returns the loader instance itself.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::setLibraryPath example

</div>

```
<?php
$app    = new Yaf_Application(__DIR__ . "/conf/application.ini");
$loader = Yaf_Loader::getInstance();

/* change the local library directory */
$loader->setLibraryPath("/var/www/shop/application/library");

/* change the global library directory */
$loader->setLibraryPath("/usr/local/share/yaf/library", true);

echo $loader->getLibraryPath(), PHP_EOL;
echo $loader->getLibraryPath(true), PHP_EOL;
?>

   
```

    /var/www/shop/application/library
    /usr/local/share/yaf/library

       

</div>

# See Also

Yaf_Loader::getLibraryPath
