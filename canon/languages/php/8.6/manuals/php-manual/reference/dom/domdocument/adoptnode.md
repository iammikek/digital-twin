<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/adoptnode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::adoptNode

Transfer a node from another document

# Description

    DOMNode DOMDocument::adoptNode(DOMNode $node)

Transfer a node from another document into the current document.

# Parameters

`node`  
The node to transfer.

# Return Values

The node that was transferred, or `false` on error.

# Errors/Exceptions

May throw a DOMException with the following error codes:

`DOM_NOT_SUPPORTED_ERR`  
Raised if the node type is not supported for document transfers.

# Examples

<div id="domdocument.adoptnode.example.basic" class="example">

<div class="title">

DOMDocument::adoptNode example

</div>

Transfers the hello element from the first document to the second one.

```
<?php
$doc1 = new DOMDocument;
$doc1->loadXML("<container><hello><world/></hello></container>");
$hello = $doc1->documentElement->firstChild;

$doc2 = new DOMDocument;
$doc2->loadXML("<root/>");
$doc2->documentElement->appendChild($doc2->adoptNode($hello));

echo $doc1->saveXML() . PHP_EOL . PHP_EOL;
echo $doc2->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <container/>

    <?xml version="1.0"?>
    <root><hello><world/></hello></root>

       

</div>

# See Also

DOMDocument::importNode
