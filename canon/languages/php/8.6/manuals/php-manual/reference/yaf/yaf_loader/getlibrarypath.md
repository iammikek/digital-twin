<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/getlibrarypath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::getLibraryPath

Retrieve the library path

# Description

    string Yaf_Loader::getLibraryPath([bool $is_global = false])

Retrieve the library directory.

# Parameters

`is_global`  
Whether to retrieve the global library directory instead of the local one.

# Return Values

The library directory as a string, or an empty string when the global library directory is requested but not set.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::getLibraryPath example

</div>

```
<?php
$loader = Yaf_Loader::getInstance(
    "/var/www/shop/application/library",
    "/usr/local/share/yaf/library"
);

/* the local library directory */
echo $loader->getLibraryPath(), PHP_EOL;

/* the global library directory */
echo $loader->getLibraryPath(true), PHP_EOL;
?>

   
```

    /var/www/shop/application/library
    /usr/local/share/yaf/library

       

</div>

# See Also

Yaf_Loader::setLibraryPath
