<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::next

Move to next element

# Description

    void SimpleXMLElement::next()

> [!WARNING]
> Prior to PHP 8.0, SimpleXMLElement::next was only declared on the subclass `SimpleXMLIterator`.

This method moves the `SimpleXMLElement` to the next element.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Move to the next element

</div>

```
<?php
$xmlElement = new SimpleXMLElement('<books><book>PHP Basics</book><book>XML basics</book></books>');
$xmlElement->rewind(); // rewind to the first element
$xmlElement->next();

var_dump($xmlElement->current());
?>

    
```

    object(SimpleXMLElement)#2 (1) {
      [0]=>
      string(10) "XML basics"
    }

        

</div>
