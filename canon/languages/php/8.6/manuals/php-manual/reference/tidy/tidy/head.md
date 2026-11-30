<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/head.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::head

tidy_get_head

Returns a

tidyNode

object starting from the \<head\> tag of the tidy parse tree

# Description

    tidyNode tidy::head()

    tidyNode tidy_get_head(tidy $tidy)

Returns a `tidyNode` object starting from the \<head\> tag of the tidy parse tree.

# Parameters

`tidy`  

# Return Values

Returns the `tidyNode` object.

# Examples

<div class="example">

<div class="title">

`tidy::head` example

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

$head = $tidy->head();
echo $head->value;
?>

    
```

    <head>
    <title>test</title>
    </head>

        

</div>

# See Also

tidy::body

tidy::html
