<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/savehtml.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::saveHTML

Dumps the internal document into a string using HTML formatting

# Description

    string DOMDocument::saveHTML([DOMNode $node = null])

Creates an HTML document from the DOM representation. This function is usually called after building a new dom document from scratch as in the example below.

# Parameters

`node`  
Optional parameter to output a subset of the document.

# Return Values

Returns the HTML, or `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

Saving a HTML tree into a string

</div>

```
<?php

$doc = new DOMDocument('1.0');

$root = $doc->createElement('html');
$root = $doc->appendChild($root);

$head = $doc->createElement('head');
$head = $root->appendChild($head);

$title = $doc->createElement('title');
$title = $head->appendChild($title);

$text = $doc->createTextNode('This is the title');
$text = $title->appendChild($text);

echo $doc->saveHTML();

?>

    
```

</div>

# See Also

DOMDocument::saveHTMLFile, DOMDocument::loadHTML, DOMDocument::loadHTMLFile
