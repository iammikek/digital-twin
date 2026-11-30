<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/parentnode/queryselectorall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\ParentNode::querySelectorAll

Returns a collection of elements that match the CSS selectors

# Description

    Dom\NodeList Dom\ParentNode::querySelectorAll(string $selectors)

Returns a collection of elements that match the CSS selectors specified in `selectors`.

# Return Values

Returns a static collection of elements that match the CSS selectors specified in `selectors`.

# Examples

<div id="dom-parentnode.queryselectorall.example.basic" class="example">

<div class="title">

Dom\ParentNode::querySelectorAll example

</div>

```
<?php
$dom = Dom\HTMLDocument::createFromString(
    '<body><div id="container"><p class="item">First</p><p class="item">Second</p><p>Third</p></div></body>',
    LIBXML_NOERROR
);

$container = $dom->getElementById('container');

$items = $container->querySelectorAll('.item');
foreach ($items as $item) {
    echo $item->textContent, "\n";
}

echo $items->length, "\n";

?>

   
```

    First
    Second
    2

       

</div>

# See Also

Dom\ParentNode::querySelector

Dom\Element::getElementsByClassName
