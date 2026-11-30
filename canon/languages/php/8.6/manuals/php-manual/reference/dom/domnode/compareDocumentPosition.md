<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/compareDocumentPosition.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::compareDocumentPosition

Compares the position of two nodes

# Description

    int DOMNode::compareDocumentPosition(DOMNode $other)

Compares the position of the other node relative to this node.

# Parameters

`other`  
The node for which the position should be compared for, relative to this node.

# Return Values

A bitmask of the `DOMNode::DOCUMENT_POSITION_*` constants.

# Examples

<div class="example">

<div class="title">

DOMNode::compareDocumentPosition example

</div>

```
<?php
$xml = <<<XML
<root>
    <child1/>
    <child2/>
</root>
XML;

$dom = new DOMDocument();
$dom->loadXML($xml);

$root = $dom->documentElement;
$child1 = $root->firstElementChild;
$child2 = $child1->nextElementSibling;

var_dump($root->compareDocumentPosition($child1));
var_dump($child2->compareDocumentPosition($child1));
?>

   
```

    int(20) // This is DOMNode::DOCUMENT_POSITION_CONTAINED_BY | DOMNode::DOCUMENT_POSITION_FOLLOWING
    int(2)  // This is DOMNode::DOCUMENT_POSITION_PRECEDING

       

</div>
