<!-- Source: PHP Documentation, php/doc-en, reference/dom/domparentnode/replacechildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMParentNode::replaceChildren

Replace children in node

# Description

    void DOMParentNode::replaceChildren(DOMNode $nodes)

Replace children in node.

# Parameters

`nodes`  
The nodes replacing the children. Strings are automatically converted to text nodes.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Calling this method on a node without an owner document now works. |

# Examples

<div class="example">

<div class="title">

DOMParentNode::replaceChildren example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadHTML('<html><p>hi</p> test <p>hi2</p></html>');

$dom->documentElement->replaceChildren('foo', $dom->createElement('p'), 'bar');
echo $dom->saveXML();
?>

   
```

    <?xml version="1.0" standalone="yes"?>

    <html>foo<p/>bar</html>

       

</div>
