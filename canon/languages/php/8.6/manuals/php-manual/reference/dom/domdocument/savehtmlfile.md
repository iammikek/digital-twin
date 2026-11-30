<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/savehtmlfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::saveHTMLFile

Dumps the internal document into a file using HTML formatting

# Description

    int DOMDocument::saveHTMLFile(string $filename)

Creates an HTML document from the DOM representation. This function is usually called after building a new dom document from scratch as in the example below.

# Parameters

`filename`  
The path to the saved HTML document.

# Return Values

Returns the number of bytes written or `false` if an error occurred.

# Examples

<div class="example">

<div class="title">

Saving a HTML tree into a file

</div>

```
<?php

$doc = new DOMDocument('1.0');
// we want a nice output
$doc->formatOutput = true;

$root = $doc->createElement('html');
$root = $doc->appendChild($root);

$head = $doc->createElement('head');
$head = $root->appendChild($head);

$title = $doc->createElement('title');
$title = $head->appendChild($title);

$text = $doc->createTextNode('This is the title');
$text = $title->appendChild($text);

echo 'Wrote: ' . $doc->saveHTMLFile("/tmp/test.html") . ' bytes'; // Wrote: 129 bytes

?>

    
```

</div>

# See Also

DOMDocument::saveHTML, DOMDocument::loadHTML, DOMDocument::loadHTMLFile
