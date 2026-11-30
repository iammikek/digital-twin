<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/getversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::getVersion

Gets extension version

# Description

    string ReflectionExtension::getVersion()

Gets the version of the extension.

# Parameters

# Return Values

The version of the extension, or `null` if the extension has no version.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::getVersion example

</div>

```
<?php
$ext = new ReflectionExtension('mysqli');
var_dump($ext->getVersion());
?>

    
```

    string(3) "0.1"

        

</div>

# See Also

ReflectionExtension::info
