<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/eval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::eval

Render a template string

# Description

    string Yaf_View_Simple::eval(string $tpl_content, [array $vars = NULL])

Renders a template given as a string and returns the result.

> [!NOTE]
> Since no template file is involved, the template directory is not consulted.

# Parameters

`tpl_content`  
The template content as a string.

`vars`  
Optional variables to assign for this render; they override assigned variables with the same name.

# Return Values

The rendered result as a string, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::eval example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $template = "<h1><?php echo htmlspecialchars($title); ?></h1>";

        /* render the template string without touching the filesystem */
        $html = $this->getView()->eval($template, array("title" => "Breaking News"));

        $this->getResponse()->setBody($html);
        return false; // skip auto-rendering
    }
}
?>

   
```

    <h1>Breaking News</h1>
       

</div>

# See Also

Yaf_View_Simple::render

Yaf_View_Simple::display
