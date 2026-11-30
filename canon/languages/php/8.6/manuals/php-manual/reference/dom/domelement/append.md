<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMElement::append

Appends nodes after the last child node

# Description

    void DOMElement::append(DOMNode $nodes)

Appends one or many `nodes` to the list of children after the last child node.

# Examples

<div id="domelement.append.example.basic" class="example">

<div class="title">

DOMElement::append example

</div>

Appends nodes in the container element.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container>hello </container>");
$world = $doc->documentElement;

$world->append("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container>hello beautiful<world/></container>

       

</div>

# See Also

DOMParentNode::append

DOMElement::prepend
