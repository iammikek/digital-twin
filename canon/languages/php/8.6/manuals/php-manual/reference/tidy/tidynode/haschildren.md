<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidynode/haschildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidyNode::hasChildren

Checks if a node has children

# Description

    bool tidyNode::hasChildren()

Tells if the node has children.

# Parameters

# Return Values

Returns `true` if the node has children, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`tidyNode::hasChildren` example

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

// the head tag
var_dump($tidy->html()->child[0]->hasChildren());

// the php inside the head tag
var_dump($tidy->html()->child[0]->child[0]->hasChildren());

?>

    
```

    bool(true)
    bool(false)

        

</div>
