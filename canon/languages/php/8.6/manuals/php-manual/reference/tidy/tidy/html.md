<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/html.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::html

tidy_get_html

Returns a

tidyNode

object starting from the \<html\> tag of the tidy parse tree

# Description

    tidyNode tidy::html()

    tidyNode tidy_get_html(tidy $tidy)

Returns a `tidyNode` object starting from the \<html\> tag of the tidy parse tree.

# Parameters

`tidy`  

# Return Values

Returns the `tidyNode` object.

# Examples

<div class="example">

<div class="title">

`tidy::html` example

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

$html = $tidy->html();
echo $html->value;
?>

    
```

    <html>
    <head>
    <title>test</title>
    </head>
    <body>
    <p>paragraph</p>
    </body>
    </html>

        

</div>

# See Also

tidy::body

tidy::head
