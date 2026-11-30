<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/prepend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::prepend

Prepends nodes before the first child node

# Description

    void DOMDocument::prepend(DOMNode $nodes)

Prepends one or many `nodes` to the list of children before the first child node.

# Examples

<div id="domdocument.prepend.example.basic" class="example">

<div class="title">

DOMDocument::prepend example

</div>

Adds nodes before the document root.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<world/>");

$doc->prepend($doc->createElement("hello"), "beautiful");

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <hello/>
    beautiful
    <world/>

       

</div>

# See Also

DOMParentNode::prepend

DOMDocument::append
