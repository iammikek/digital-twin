<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/element/getelementsbyclassname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Dom\Element::getElementsByClassName

Returns a collection of descendant elements that have the given classes

# Description

    Dom\HTMLCollection Dom\Element::getElementsByClassName(string $classNames)

Returns a `Dom\HTMLCollection` of the descendants of this element, in document order, whose `class` attribute contains all the classes given in `classNames`. The element itself is never part of the collection.

# Parameters

`classNames`  
One or more class names separated by ASCII whitespace. An element only matches if it has every one of these classes, in any order.

Class names are compared case-sensitively, unless the document is in quirks mode, in which case the comparison is ASCII case-insensitive.

# Return Values

Returns a `Dom\HTMLCollection` of the matching elements. The collection is empty if no element matches, or if `classNames` contains no class name, for example when it is an empty string or only whitespace.

# Errors/Exceptions

Throws a ValueError if `classNames` contains a null byte.

# Examples

<div id="dom-element.getelementsbyclassname.example.basic" class="example">

<div class="title">

Dom\Element::getElementsByClassName example

</div>

```
<?php

$dom = Dom\HTMLDocument::createFromString(
    '<body><div id="list">'
        . '<p class="item new">One</p>'
        . '<p class="item">Two</p>'
        . '<p class="Item">Three</p>'
        . '</div></body>',
    LIBXML_NOERROR
);

$list = $dom->getElementById('list');

foreach ($list->getElementsByClassName('new  item') as $element) {
    echo $element->textContent, "\n";
}

echo $list->getElementsByClassName('item')->length, "\n";

   
```

    One
    2

       

</div>

# See Also

Dom\ParentNode::querySelectorAll

Dom\Element::\$classList

Dom\TokenList
