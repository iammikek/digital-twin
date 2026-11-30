<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::current

Returns the current element

# Description

    SimpleXMLElement SimpleXMLElement::current()

> [!WARNING]
> Prior to PHP 8.0, SimpleXMLElement::current was only declared on the subclass `SimpleXMLIterator`.

This method returns the current element as a `SimpleXMLElement` object.

# Parameters

# Return Values

Returns the current element as a `SimpleXMLElement` object.

# Errors/Exceptions

Throws an `Error` on failure.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | An `Error` is now thrown if SimpleXMLElement::current is called on an invalid iterator. Previously, `null` was returned. |

# Examples

<div class="example">

<div class="title">

Return the current element

</div>

```
<?php
$xmlElement = new SimpleXMLElement('<books><book>PHP basics</book><book>XML basics</book></books>');

$xmlElement->rewind(); // rewind to first element, otherwise current() won't work
var_dump($xmlElement->current());
?>

    
```

    object(SimpleXMLElement)#2 (1) {
      [0]=>
      string(10) "PHP basics"
    }

        

</div>

# See Also

SimpleXMLElement::key, SimpleXMLElement::next, SimpleXMLElement::rewind, SimpleXMLElement::valid, `SimpleXMLElement`
