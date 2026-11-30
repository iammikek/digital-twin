<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::contains

Checks if node contains other node

# Description

    bool DOMNode::contains(DOMNode $other)

Checks if node contains `other` node.

# Parameters

`other`  
Node to be checked.

# Return Values

Returns `true` if node contains `other` node, `false` otherwise.

# Examples

<div class="example">

<div class="title">

DOMNode::contains example

</div>

```
<?php

$dom = new DOMDocument();
$dom->loadXML(<<<XML

<html>
   <body>
       <main>
           <p>Hello, world!</p>
       </main>
   </body>
</html>
XML);

$xpath = new DOMXPath($dom);
$main = $xpath->query("//main")[0];

var_dump($dom->documentElement->contains($main));
?>

   
```

    bool(true)

       

</div>
