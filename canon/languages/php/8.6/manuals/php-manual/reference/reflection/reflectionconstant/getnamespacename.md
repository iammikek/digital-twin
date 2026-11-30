<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getnamespacename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getNamespaceName

Gets namespace name

# Description

    string ReflectionConstant::getNamespaceName()

Gets the namespace name of the constant.

# Parameters

# Return Values

The namespace name, or an empty string for the global namespace.

# Examples

<div class="example">

<div class="title">

ReflectionConstant::getNamespaceName example

</div>

```
<?php
namespace Foo {
   const BAR = 'bar';
   var_dump((new \ReflectionConstant('Foo\BAR'))->getNamespaceName());
}

namespace {
   const BAR = 'bar';
   var_dump((new \ReflectionConstant('BAR'))->getNamespaceName());
}
?>

   
```

    string(3) "Foo"
    string(0) ""

       

</div>
