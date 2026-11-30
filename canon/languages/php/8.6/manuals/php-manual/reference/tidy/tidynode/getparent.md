<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/getparent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::getParent

Returns the parent node of the current node

# Description

    tidyNode tidyNode::getParent()

Returns the parent node of the current node.

# Parameters

# Return Values

Returns a `tidyNode` if the node has a parent, or `null` otherwise.

# Examples

<div class="example">

<div class="title">

`tidyNode::getParent` example

</div>

```
<?php

$html = <<< HTML
<html><head>
<?php echo '<title>title</title>'; ?>
<# 
  /* JSTE code */
  alert('Hello World'); 
#>
 </head>
 <body>
 Hello World
 </body>
</html>

HTML;


$tidy = tidy_parse_string($html);
$num = 0;

$node = $tidy->html()->child[0]->child[0];

var_dump($node->getParent()->name);
?>

    
```

    string(4) "head"

        

</div>

# See Also

tidyNode::getPreviousSibling

tidyNode::getNextSibling
