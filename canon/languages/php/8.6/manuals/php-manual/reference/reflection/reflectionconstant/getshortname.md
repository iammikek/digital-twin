<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getshortname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getShortName

Gets short name

# Description

    string ReflectionConstant::getShortName()

Gets the short name of the constant, the part without the namespace.

# Parameters

# Return Values

The short name of the constant.

# Examples

<div class="example">

<div class="title">

ReflectionConstant::getShortName example

</div>

```
<?php
namespace Foo;

const BAR = 'bar';

echo (new \ReflectionConstant('Foo\BAR'))->getShortName();
?>

   
```

    BAR

       

</div>

# See Also

ReflectionConstant::getName
