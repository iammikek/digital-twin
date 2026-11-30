<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocumentfragment/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocumentFragment::append

Appends nodes after the last child node

# Description

    void DOMDocumentFragment::append(DOMNode $nodes)

Appends one or many `nodes` to the list of children after the last child node.

# Examples

<div id="domdocumentfragment.append.example.basic" class="example">

<div class="title">

DOMDocumentFragment::append example

</div>

Appends nodes in the fragment.

```
<?php
$doc = new DOMDocument;
$fragment = $doc->createDocumentFragment();
$fragment->appendChild($doc->createElement("hello"));

$fragment->append("beautiful", $doc->createElement("world"));

echo $doc->saveXML($fragment);
?>

   
```

    <hello/>beautiful<world/>

       

</div>

# See Also

DOMParentNode::append

DOMDocumentFragment::prepend
