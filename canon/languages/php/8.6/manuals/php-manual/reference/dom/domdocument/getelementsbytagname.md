<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocument/getelementsbytagname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMDocument::getElementsByTagName

Searches for all elements with given local tag name

# Description

    DOMNodeList DOMDocument::getElementsByTagName(string $qualifiedName)

This function returns a new instance of class `DOMNodeList` containing all the elements with a given local tag name.

# Parameters

`qualifiedName`  
The local name (without namespace) of the tag to match on. The special value `*` matches all tags.

# Return Values

A new `DOMNodeList` object containing all the matched elements.

# Examples

<div id="domdocument.getelementsbytagname.example.basic" class="example">

<div class="title">

Basic Usage Example

</div>

```
<?php
$xml = <<< XML
<?xml version="1.0" encoding="utf-8"?>
<books>
 <book>Patterns of Enterprise Application Architecture</book>
 <book>Design Patterns: Elements of Reusable Software Design</book>
 <book>Clean Code</book>
</books>
XML;

$dom = new DOMDocument;
$dom->loadXML($xml);
$books = $dom->getElementsByTagName('book');
foreach ($books as $book) {
    echo $book->nodeValue, PHP_EOL;
}
?>

    
```

    Patterns of Enterprise Application Architecture
    Design Patterns: Elements of Reusable Software Design
    Clean Code

        

</div>

# See Also

DOMDocument::getElementsByTagNameNS
