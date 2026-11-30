<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getextensionname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getExtensionName

Gets name of the defining extension

# Description

    string ReflectionConstant::getExtensionName()

Gets the name of the extension which defined the constant.

# Parameters

# Return Values

The name of the extension which defined the constant, or `false` for user-defined constants.

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionConstant::getExtensionName

</div>

```
<?php
var_dump((new ReflectionConstant('SQLITE3_TEXT'))->getExtensionName());
?>

   
```

    string(7) "sqlite3"

       

</div>

# See Also

ReflectionConstant::getExtension
