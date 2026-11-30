<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/getnodepath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::getNodePath

Get an XPath for a node

# Description

    string DOMNode::getNodePath()

Gets an XPath location path for the node.

# Parameters

# Return Values

Returns a `string` containing the XPath, or `null` in case of an error.

# Examples

<div class="example">

<div class="title">

DOMNode::getNodePath example

</div>

```
<?php
// Create a new DOMDocument instance
$dom = new DOMDocument;

// Load the XML
$dom->loadXML('
<fruits>
 <apples>
  <apple>braeburn</apple>
  <apple>granny smith</apple>
 </apples>
 <pears>
  <pear>conference</pear>
 </pears>
</fruits>
');

// Print XPath for each element
foreach ($dom->getElementsByTagName('*') as $node) {
    echo $node->getNodePath() . "\n";
}
?>

    
```

    /fruits
    /fruits/apples
    /fruits/apples/apple[1]
    /fruits/apples/apple[2]
    /fruits/pears
    /fruits/pears/pear

        

</div>

# See Also

`DOMXPath`
