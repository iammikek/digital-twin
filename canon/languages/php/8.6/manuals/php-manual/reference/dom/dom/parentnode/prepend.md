<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/parentnode/prepend.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\ParentNode::prepend

# Description

    void Dom\ParentNode::prepend(Dom\Node $nodes)

# Examples

<div id="dom-parentnode.prepend.example.basic" class="example">

<div class="title">

Dom\ParentNode::prepend example

</div>

```
<?php
$dom = Dom\HTMLDocument::createFromString(
    '<body><ul id="list"><li>One</li></ul></body>',
    LIBXML_NOERROR
);

$list = $dom->getElementById('list');

$li = $dom->createElement('li');
$li->textContent = 'Minus One';
$list->prepend('Zero', $li);

echo $dom->saveHtml($list), "\n";
?>

   
```

    <ul id="list">Zero<li>Minus One</li><li>One</li></ul>

       

</div>

# See Also

Dom\ParentNode::append
