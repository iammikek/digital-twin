<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/isjste.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::isJste

Checks if this node is JSTE

# Description

    bool tidyNode::isJste()

Tells if the node is JSTE.

# Parameters

# Return Values

Returns `true` if the node is JSTE, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Extract JSTE code from a mixed HTML document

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

<?php
  // PHP code
  echo 'hello world!';
?>

<%
  /* ASP code */
  response.write("Hello World!")
%>

<!-- Comments -->
Hello World
</body></html>
Outside HTML
HTML;


$tidy = tidy_parse_string($html);
$num = 0;

get_nodes($tidy->html());

function get_nodes($node) {

    // check if the current node is of requested type
    if($node->isJste()) {
        echo "\n\n# jste node #" . ++$GLOBALS['num'] . "\n";
        echo $node->value;
    }

    // check if the current node has children
    if($node->hasChildren()) {
        foreach($node->child as $child) {
            get_nodes($child);
        }
    }
}

?>

    
```

    # jste node #1
    <# 
      /* JSTE code */
      alert('Hello World'); 
    #>

        

</div>
