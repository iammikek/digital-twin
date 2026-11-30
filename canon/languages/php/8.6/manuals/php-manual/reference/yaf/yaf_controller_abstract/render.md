<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/render.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::render

Render view template

# Description

    string Yaf_Controller_Abstract::render(string $tpl, [array $parameters])

Renders the view script `tpl` and returns the output, unlike Yaf_Controller_Abstract::display.

# Parameters

`tpl`  
The view script name, relative to the view path.

`parameters`  
An associative array of variables to export to the view script for this rendering.

# Return Values

The rendered output as a `string` on success, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::render example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        // do not auto-render the default template
        Yaf_Dispatcher::getInstance()->disableView();

        // render product/index.phtml and return the output
        // instead of sending it directly (as display() would)
        $html = $this->render("product/index.phtml", array(
            "products" => array("yaf", "php"),
        ));

        // post-process and set it as the response body
        $this->getResponse()->setBody($html);
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::display, Yaf_Dispatcher::autoRender
