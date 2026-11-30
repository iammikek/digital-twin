<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getextension.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getExtension

Gets

ReflectionExtension

of the defining extension

# Description

    ReflectionExtension ReflectionConstant::getExtension()

Gets a `ReflectionExtension` object for the extension which defined the constant.

# Parameters

# Return Values

A `ReflectionExtension` object representing the extension which defined the constant, or `null` for user-defined constants.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionConstant::getExtension

</div>

```
<?php
var_dump((new ReflectionConstant('SQLITE3_TEXT'))->getExtension());
?>

   
```

    object(ReflectionExtension)#2 (1) {
      ["name"]=>
      string(7) "sqlite3"
    }

       

</div>

# See Also

ReflectionConstant::getExtensionName
