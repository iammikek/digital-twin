<!-- Source: PHP Documentation, php/doc-en, reference/com/variant.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The VARIANT is COM's equivalent of the PHP zval; it is a structure that can contain a value with a range of different possible types. The variant class provided by the COM extension allows you to have more control over the way that PHP passes values to and from COM.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

variant

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# variant examples

<div id="com.variant.example.php5" class="example" role="class">

<div class="title">

variant example

</div>

```
<?php
$v = new variant(42);
print "The type is " . variant_get_type($v) . "<br/>";
print "The value is " . $v . "<br/>";
?>

     
```

</div>

> [!NOTE]
> When returning a value or fetching a variant property, the variant is converted to a PHP value only when there is a direct mapping between the types that would not result in a loss of information. In all other cases, the result is returned as an instance of the variant class. You can force PHP to convert or evaluate the variant as a PHP native type by using a casting operator explicitly, or implicitly casting to a string by `print`ing it. You may use the wide range of variant functions to perform arithmetic operations on variants without forcing a conversion or risking a loss of data.

<div data-wrapper="1" role="class">

See also `variant_get_type`.

</div>
