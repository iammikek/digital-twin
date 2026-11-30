<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::valid

Check whether the current element is valid

# Description

    bool SimpleXMLElement::valid()

> [!WARNING]
> Prior to PHP 8.0, SimpleXMLElement::valid was only declared on the subclass `SimpleXMLIterator`.

This method checks if the current element is valid after calls to SimpleXMLElement::rewind or SimpleXMLElement::next.

# Parameters

# Return Values

Returns `true` if the current element is valid, otherwise `false`

# Examples

<div class="example">

<div class="title">

Check whether the current element is valid

</div>

```
<?php
$xmlElement = new SimpleXMLElement('<books><book>SQL Basics</book></books>');

$xmlElement->rewind(); // rewind to the first element
echo var_dump($xmlElement->valid()); // bool(true)

$xmlElement->next(); // advance to the next element
echo var_dump($xmlElement->valid()); // bool(false) because there is only one element
?>

    
```

</div>
