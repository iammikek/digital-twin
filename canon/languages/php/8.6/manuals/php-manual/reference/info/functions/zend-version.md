<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/zend-version.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zend_version

Gets the version of the current Zend engine

# Description

    string zend_version()

Returns a string containing the version of the currently running Zend Engine.

# Parameters

# Return Values

Returns the Zend Engine version number, as a string.

# Examples

<div class="example">

<div class="title">

`zend_version` example

</div>

```
<?php
echo "Zend engine version: " . zend_version();
?>

    
```

    Zend engine version: 2.2.0

        

</div>

# See Also

`phpinfo`, `phpcredits`, `phpversion`
