<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getValue

Gets value

# Description

    mixed ReflectionConstant::getValue()

Gets the value of the constant.

# Parameters

# Return Values

The value of the constant.

# Examples

<div class="example">

<div class="title">

ReflectionProperty::getValue example

</div>

```
<?php
const FOO = 'foo';

var_dump((new \ReflectionConstant('FOO'))->getValue());
?>

   
```

    string(3) "foo"

       

</div>
