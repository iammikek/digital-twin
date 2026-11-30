<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/istext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::isText

Checks if a node represents text (no markup)

# Description

    bool tidyNode::isText()

Tells if the node represents a text (without any markup).

# Parameters

# Return Values

Returns `true` if the node represent a text, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Extract text from a mixed HTML document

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
    if($node->isText()) {
        echo "\n\n# text node #" . ++$GLOBALS['num'] . "\n";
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

    # text node #1
    Hello World

    # text node #2
    Outside HTML

        

</div>
