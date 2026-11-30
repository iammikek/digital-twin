<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/getlineno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::getLineNo

Get line number for a node

# Description

    int DOMNode::getLineNo()

Gets line number for where the node was defined at parse time.

# Parameters

# Return Values

Returns the line number where the node was defined at parse time. If the node was created manually, the return value will be `0`.

# Examples

<div class="example">

<div class="title">

DOMNode::getLineNo example

</div>

```
<?php
// XML dump for below example
$xml = <<<XML
<?xml version="1.0" encoding="utf-8"?>
<root>
    <node />
</root>
XML;

// Create a new DOMDocument instance
$dom = new DOMDocument;

// Load the XML
$dom->loadXML($xml);

// Print where the line where the 'node' element was defined in
printf('The <node> tag is defined on line %d', $dom->getElementsByTagName('node')->item(0)->getLineNo());
?>

    
```

    The <node> tag is defined on line 3

        

</div>
