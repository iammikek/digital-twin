<!-- Source: PHP Documentation, php/doc-en, reference/dom/domxpath/evaluate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMXPath::evaluate

Evaluates the given XPath expression and returns a typed result if possible

# Description

    mixed DOMXPath::evaluate(string $expression, [DOMNode $contextNode = null], [bool $registerNodeNS = true])

Executes the given XPath `expression` and returns a typed result if possible.

# Parameters

`expression`  
The XPath expression to execute.

`contextNode`  
The optional `contextNode` can be specified for doing relative XPath queries. By default, the queries are relative to the root element.

# Return Values

Returns a typed result if possible or a `DOMNodeList` containing all nodes matching the given XPath `expression`.

If the `expression` is malformed or the `contextNode` is invalid, DOMXPath::evaluate returns `false`.

# Examples

<div class="example">

<div class="title">

Getting the count of all the english books

</div>

```
<?php

$doc = new DOMDocument;

$doc->load('examples/book-dcobook.xml');

$xpath = new DOMXPath($doc);

$tbody = $doc->getElementsByTagName('tbody')->item(0);

// our query is relative to the tbody node
$query = 'count(row/entry[. = "en"])';

$entries = $xpath->evaluate($query, $tbody);
echo "There are $entries english books\n";

?>

    
```

    There are 2 english books

        

</div>

# See Also

DOMXPath::query
