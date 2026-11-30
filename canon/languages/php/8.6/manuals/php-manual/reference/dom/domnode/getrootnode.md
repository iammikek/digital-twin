<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/getrootnode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::getRootNode

Get root node

# Description

    DOMNode DOMNode::getRootNode([array $options = null])

Get root node.

# Parameters

`options`  
This parameter has no effect yet.

# Return Values

Returns the root node.

# Examples

<div class="example">

<div class="title">

DOMNode::getRootNode example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadXML('<?xml version="1.0"?><html><body/></html>');

var_dump($dom->documentElement->firstElementChild->getRootNode() === $dom);
?>

   
```

    bool(true)

       

</div>
