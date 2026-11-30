<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/replacechildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::replaceChildren

Replace children in document

# Description

    void DOMDocument::replaceChildren(DOMNode $nodes)

Replaces the children in the document with new `nodes`.

# Examples

<div id="domdocument.replacechildren.example.basic" class="example">

<div class="title">

DOMDocument::replaceChildren example

</div>

Replaces the children with new nodes.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><hello/></container>");

$doc->replaceChildren("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    beautiful
    <world/>

       

</div>

# See Also

DOMParentNode::replaceChildren

DOMDocument::append

DOMDocument::prepend
