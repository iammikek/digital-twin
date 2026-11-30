<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/body.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::body

tidy_get_body

Returns a

tidyNode

object starting from the \<body\> tag of the tidy parse tree

# Description

    tidyNode tidy::body()

    tidyNode tidy_get_body(tidy $tidy)

Returns a `tidyNode` object starting from the \<body\> tag of the tidy parse tree.

# Parameters

`tidy`  

# Return Values

Returns a `tidyNode` object starting from the \<body\> tag of the tidy parse tree.

# Examples

<div class="example">

<div class="title">

`tidy::getBody` example

</div>

```
<?php
$html = '
<html>
  <head>
    <title>test</title>
  </head>
  <body>
    <p>paragraph</p>
  </body>
</html>';

$tidy = tidy_parse_string($html);

$body = $tidy->Body();
echo $body->value;
?>

    
```

    <body>
    <p>paragraph</p>
    </body>

        

</div>

# See Also

tidy::head

tidy::html
