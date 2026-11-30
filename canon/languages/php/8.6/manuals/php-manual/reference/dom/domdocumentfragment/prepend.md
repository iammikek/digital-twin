<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocumentfragment/prepend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocumentFragment::prepend

Prepends nodes before the first child node

# Description

    void DOMDocumentFragment::prepend(DOMNode $nodes)

Prepends one or many `nodes` to the list of children before the first child node.

# Examples

<div id="domdocumentfragment.prepend.example.basic" class="example">

<div class="title">

DOMDocumentFragment::prepend example

</div>

Prepends nodes before the fragment root.

```
<?php
$doc = new DOMDocument;
$fragment = $doc->createDocumentFragment();
$fragment->appendChild($doc->createElement("world"));

$fragment->prepend($doc->createElement("hello"), "beautiful");

echo $doc->saveXML($fragment);
?>

   
```

    <hello/>beautiful<world/>

       

</div>

# See Also

DOMParentNode::prepend

DOMDocumentFragment::append
