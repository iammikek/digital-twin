<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/prepend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::prepend

Prepends nodes before the first child node

# Description

    void DOMElement::prepend(DOMNode $nodes)

Prepends one or many `nodes` to the list of children before the first child node.

# Examples

<div id="domelement.prepend.example.basic" class="example">

<div class="title">

DOMElement::prepend example

</div>

Prepends nodes in the container element.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container> world</container>");
$world = $doc->documentElement;

$world->prepend($doc->createElement("hello"), "beautiful");

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container><hello/>beautiful world</container>

       

</div>

# See Also

DOMParentNode::prepend

DOMElement::append
