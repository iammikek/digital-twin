<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::append

Appends nodes after the last child node

# Description

    void DOMDocument::append(DOMNode $nodes)

Appends one or many `nodes` to the list of children after the last child node.

# Examples

<div id="domdocument.append.example.basic" class="example">

<div class="title">

DOMDocument::append example

</div>

Adds nodes after the document root.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<hello/>");

$doc->append("beautiful", $doc->createElement("world"));

echo $doc->saveXML();
?>

   
```

    <?xml version="1.0"?>
    <hello/>
    beautiful
    <world/>

       

</div>

# See Also

DOMParentNode::append

DOMDocument::prepend
