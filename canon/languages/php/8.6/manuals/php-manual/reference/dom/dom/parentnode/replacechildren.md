<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/parentnode/replacechildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\ParentNode::replaceChildren

# Description

    void Dom\ParentNode::replaceChildren(Dom\Node $nodes)

# Examples

<div class="example">

<div class="title">

Dom\ParentNode::replaceChildren example

</div>

```
<?php
$dom = Dom\HTMLDocument::createFromString('<html><p>hi</p> test <p>hi2</p></html>');

$dom->documentElement->replaceChildren('foo', $dom->createElement('p'), 'bar');
echo $dom->saveHtml();
?>

   
```

    <html>foo<p></p>bar</html>

       

</div>
