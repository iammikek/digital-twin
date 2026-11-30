<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/getprevioussibling.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::getPreviousSibling

Returns the previous sibling node of the current node

# Description

    tidyNode tidyNode::getPreviousSibling()

Returns the previous sibling node of the current node.

# Parameters

# Return Values

Returns a `tidyNode` if the node has a previous sibling, or `null` otherwise.

# Examples

<div class="example">

<div class="title">

`tidyNode::getPreviousSibling` example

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
var_dump($node->child[1]->getPreviousSibling()->value);

?>

   
```

    string(13) "<p>Hello</p>
    "

       

</div>

# See Also

tidyNode::getParent

tidyNode::getNextSibling
