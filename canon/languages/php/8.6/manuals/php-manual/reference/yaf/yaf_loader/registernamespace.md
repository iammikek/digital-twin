<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/registernamespace.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::registerNamespace

Alias of registerLocalNamespace

# Description

    Yaf_Loader Yaf_Loader::registerNamespace(string $namespace, [string $path = null])

Alias of Yaf_Loader::registerLocalNamespace.

# Parameters

`namespace`  
A namespace prefix string, or an array of prefix/path pairs (when the value is a path string) or prefix strings.

`path`  
The directory to look up the namespace in. If not given, the local library directory is used.

# Return Values

Returns the loader instance itself on success, or `false` if an invalid parameter is provided.

# Examples

<div class="example">

<div class="title">

Yaf_Loader::registerNamespace example

</div>

```
<?php
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initLoader()
    {
        /* registerNamespace() is an alias of registerLocalNamespace() */
        Yaf_Loader::getInstance()->registerNamespace(
            "Vendor",
            APPLICATION_PATH . "/library/Vendor"
        );
    }
}

/* new Vendor_Payment_Gateway() is now looked up in
 * APPLICATION_PATH/library/Vendor/Payment/Gateway.php */
?>

   
```

</div>

# See Also

Yaf_Loader::registerLocalNamespace
