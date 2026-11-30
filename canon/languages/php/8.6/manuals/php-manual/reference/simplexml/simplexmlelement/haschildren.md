<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/haschildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::hasChildren

Checks whether the current element has sub elements

# Description

    bool SimpleXMLElement::hasChildren()

> [!WARNING]
> Prior to PHP 8.0, SimpleXMLElement::hasChildren was only declared on the subclass `SimpleXMLIterator`.

This method checks whether the current `SimpleXMLElement` element has sub-elements.

# Parameters

# Return Values

`true` if the current element has sub-elements, otherwise `false`

# Examples

<div class="example">

<div class="title">

Check whether the current element has sub-elements

</div>

```
<?php
$xml = <<<XML
<books>
    <book>
        <title>PHP Basics</title>
        <author>Jim Smith</author>
    </book>
    <book>XML basics</book>
</books>
XML;

$xmlElement = new SimpleXMLElement($xml);
for ($xmlElement->rewind(); $xmlElement->valid(); $xmlElement->next()) {
    if ($xmlElement->hasChildren()) {
        var_dump($xmlElement->current());
    }
}
?>

    
```

    object(SimpleXMLElement)#2 (2) {
      ["title"]=>
      string(10) "PHP Basics"
      ["author"]=>
      string(9) "Jim Smith"
    }

        

</div>
