<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/root.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::root

tidy_get_root

Returns a

tidyNode

object representing the root of the tidy parse tree

# Description

    tidyNode tidy::root()

    tidyNode tidy_get_root(tidy $tidy)

Returns a `tidyNode` object representing the root of the tidy parse tree.

# Parameters

`tidy`  

# Return Values

Returns the `tidyNode` object.

# Examples

<div class="example">

<div class="title">

`tidy::root` example

</div>

```
<?php

$html = <<< HTML
<html><body>

<p>paragraph</p>
<br/>

</body></html>
HTML;

$tidy = tidy_parse_string($html);
dump_nodes($tidy->root(), 1);


function dump_nodes($node, $indent) {

    if($node->hasChildren()) {
        foreach($node->child as $child) {
            echo str_repeat('.', $indent*2) . ($child->name ? $child->name : '"'.$child->value.'"'). "\n";

            dump_nodes($child, $indent+1);
        }
    }
}
?>

    
```

    ..html
    ....head
    ......title
    ....body
    ......p
    ........"paragraph"
    ......br

        

</div>
