<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/parentnode/queryselector.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\ParentNode::querySelector

Returns the first element that matches the CSS selectors

# Description

    Dom\Element Dom\ParentNode::querySelector(string $selectors)

Returns the first element that matches the CSS selectors specified in `selectors`.

# Parameters

`selectors`  
A string containing one or more CSS selectors.

# Return Values

Returns the first `Dom\Element` that matches `selectors`. Returns `null` if no element matches.

# Errors/Exceptions

Throws a DOMException with code `Dom\SYNTAX_ERR` when `selectors` is not a valid CSS selector string.

# Examples

<div id="dom-parentnode.queryselector.example.basic" class="example">

<div class="title">

Dom\ParentNode::querySelector example

</div>

```
<?php
$dom = Dom\HTMLDocument::createFromString(
    '<body><div id="container"><p class="item">First</p><p class="item">Second</p></div></body>',
    LIBXML_NOERROR
);

$container = $dom->getElementById('container');

$firstItem = $container->querySelector('.item');
echo $firstItem->textContent, "\n";

echo $container->querySelector('p.item')->textContent, "\n";

?>

   
```

    First
    First

       

</div>

# See Also

Dom\ParentNode::querySelectorAll
