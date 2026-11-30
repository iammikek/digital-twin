<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getName

Gets name

# Description

    string ReflectionConstant::getName()

Gets the name of the constant.

# Parameters

# Return Values

The constants name, which is composed of its namespace and name.

# Examples

<div class="example">

<div class="title">

ReflectionConstant::getName example

</div>

```
<?php
namespace Foo;

const BAR = 'bar';

echo (new \ReflectionConstant('Foo\BAR'))->getName();
?>

   
```

    Foo\BAR

       

</div>

# See Also

ReflectionConstant::getNamespaceName
