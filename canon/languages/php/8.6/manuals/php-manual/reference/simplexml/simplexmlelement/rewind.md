<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::rewind

Rewind to the first element

# Description

    void SimpleXMLElement::rewind()

> [!WARNING]
> Prior to PHP 8.0, SimpleXMLElement::rewind was only declared on the subclass `SimpleXMLIterator`.

This method rewinds the `SimpleXMLElement` to the first element.

> [!NOTE]
> As of PHP 8.4.0, calling get methods (such as SimpleXMLElement::asXML or SimpleXMLElement::getName) or casting a `SimpleXMLElement` to a `string` no longer implicitly rewinds the iterator. Where required, the iterator must be rewound explicitly by calling this method.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Rewind to the first element

</div>

```
<?php
$xmlElement = new SimpleXMLElement('<books><book>PHP Basics</book><book>XML Basics</book></books>');
$xmlElement->rewind();

var_dump($xmlElement->current());
?>

    
```

    object(SimpleXMLElement)#2 (1) {
      [0]=>
      string(10) "PHP Basics"
    }

        

</div>
