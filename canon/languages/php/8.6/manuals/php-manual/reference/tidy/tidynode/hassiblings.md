<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/hassiblings.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::hasSiblings

Checks if a node has siblings

# Description

    bool tidyNode::hasSiblings()

Tells if the node has siblings.

# Parameters

# Return Values

Returns `true` if the node has siblings, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`tidyNode::hasSiblings` example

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

// the html tag
var_dump($tidy->html()->hasSiblings());

// the head tag
var_dump($tidy->html()->child[0]->hasSiblings());

?>

    
```

    bool(false)
    bool(true)

        

</div>
