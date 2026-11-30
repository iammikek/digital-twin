<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/import.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::import

Load a PHP script

# Description

    bool Yaf_Loader::import(string $file)

Load a PHP script file once. If the file is not an absolute path, it is looked up under the local library directory.

A file is only included once; calling Yaf_Loader::import again with the same file returns `true` without re-including it.

# Parameters

`file`  
The file to load.

# Return Values

Returns `true` on success (including when the file was already loaded), or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::import example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initHelpers()
    {
        /* a relative path is looked up under the library
         * directory, i.e. APPLICATION_PATH/library/functions/format.php */
        Yaf_Loader::import("functions/format.php");
    }
}
?>

   
```

</div>

<div class="example">

<div class="title">

A file is imported only once

</div>

```
<?php
/* an absolute path is used as-is */
Yaf_Loader::import("/var/www/shop/application/library/Legacy/csv_export.php");

/* importing the same file again does nothing and returns true */
var_dump(
    Yaf_Loader::import("/var/www/shop/application/library/Legacy/csv_export.php")
);
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Loader::autoload
