<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocumentfragment/replacechildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocumentFragment::replaceChildren

Replace children in fragment

# Description

    void DOMDocumentFragment::replaceChildren(DOMNode $nodes)

Replaces the children in the document fragment with new `nodes`.

# Examples

<div id="domdocumentfragment.replacechildren.example.basic" class="example">

<div class="title">

DOMDocumentFragment::replaceChildren example

</div>

Replaces the children with new nodes.

```
<?php
$doc = new DOMDocument;
$doc->loadXML("<container><hello/></container>");
$fragment = $doc->createDocumentFragment();
$fragment->append("hello");

$fragment->replaceChildren("beautiful", $doc->createElement("world"));

echo $doc->saveXML($fragment);
?>

   
```

    beautiful<world/>

       

</div>

# See Also

DOMParentNode::replaceChildren

DOMDocumentFragment::append

DOMDocumentFragment::prepend
