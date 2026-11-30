<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement/getchildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SimpleXMLElement::getChildren

Returns the sub-elements of the current element

# Description

    SimpleXMLElement SimpleXMLElement::getChildren()

> [!WARNING]
> Prior to PHP 8.0, SimpleXMLElement::getChildren was only declared on the subclass `SimpleXMLIterator`.

This method returns a `SimpleXMLElement` object containing sub-elements of the current `SimpleXMLElement` element.

# Parameters

# Return Values

Returns a `SimpleXMLElement` object containing the sub-elements of the current element.

# Examples

<div class="example">

<div class="title">

Return the sub-elements of the current element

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
    foreach($xmlElement->getChildren() as $name => $data) {
    echo "The $name is '$data' from the class " . get_class($data) . "\n";
    }
}
?>

    
```

    The title is 'PHP Basics' from the class SimpleXMLElement
    The author is 'Jim Smith' from the class SimpleXMLElement

        

</div>
