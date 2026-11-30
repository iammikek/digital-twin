<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/isequalnode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::isEqualNode

Checks that both nodes are equal

# Description

    bool DOMNode::isEqualNode(DOMNode $otherNode)

Checks that both nodes are equal.

# Parameters

`otherNode`  
The node.

# Return Values

Returns `true` if both nodes are equal, `false` otherwise.

# Examples

<div class="example">

<div class="title">

DOMNode::isEqualNode example

</div>

```
<?php

$dom1 = (new DOMDocument())->createElement('h1', 'Hello World!');
$dom2 = (new DOMDocument())->createElement('h1', 'Hello World!');

var_dump($dom1->isEqualNode($dom2));
?>

   
```

    bool(true)

       

</div>
