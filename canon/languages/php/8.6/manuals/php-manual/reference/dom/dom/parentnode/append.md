<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/parentnode/append.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\ParentNode::append

# Description

    void Dom\ParentNode::append(Dom\Node $nodes)

# Examples

<div id="dom-parentnode.append.example.basic" class="example">

<div class="title">

Dom\ParentNode::append example

</div>

```
<?php
$dom = Dom\HTMLDocument::createFromString(
    '<body><ul id="list"><li>One</li></ul></body>',
    LIBXML_NOERROR
);

$list = $dom->getElementById('list');

$li = $dom->createElement('li');
$li->textContent = 'Three';
$list->append('Two', $li);

echo $dom->saveHtml($list), "\n";
?>

   
```

    <ul id="list"><li>One</li>Two<li>Three</li></ul>

       

</div>

# See Also

Dom\ParentNode::prepend
