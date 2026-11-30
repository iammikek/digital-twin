<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/getnextsibling.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::getNextSibling

Returns the next sibling node of the current node

# Description

    tidyNode tidyNode::getNextSibling()

Returns the next sibling node of the current node.

# Parameters

# Return Values

Returns a `tidyNode` if the node has a next sibling, or `null` otherwise.

# Examples

<div class="example">

<div class="title">

`tidyNode::getNextSibling` example

</div>

```
<?php

$html = <<< HTML
<html>
 <head>
 </head>
 <body>
  <p>Hello</p><p>World</p>
 </body>
</html>

HTML;


$tidy = tidy_parse_string($html);

$node = $tidy->body();
var_dump($node->child[0]->getNextSibling()->value);

?>

   
```

    string(13) "<p>World</p>
    "

       

</div>

# See Also

tidyNode::getParent

tidyNode::getPreviousSibling
