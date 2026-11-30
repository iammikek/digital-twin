<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/display.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::display

Render and display a view

# Description

    bool Yaf_Controller_Abstract::display(string $tpl, [array $parameters])

Renders the view script `tpl` and sends the result directly, unlike Yaf_Controller_Abstract::render, which returns the rendered output instead. Auto-rendering of the default action template is controlled by Yaf_Dispatcher::autoRender.

# Parameters

`tpl`  
The view script name, relative to the view path.

`parameters`  
An associative array of variables to export to the view script for this rendering, overriding those assigned through the view engine.

# Return Values

Returns `true` on success, or `false` / `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::display example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function listAction() {
        // render product/list.phtml and send the result directly
        // to the client, exporting $products to this rendering
        $this->display("product/list.phtml", array(
            "products" => array("yaf", "php"),
        ));
    }
}
?>

   
```

</div>

<div class="example">

<div class="title">

Template example

</div>

```
<!-- application/views/product/list.phtml -->
<ul>
<?php foreach ($products as $product) { ?>
    <li><?php echo $product; ?></li>
<?php } ?>
</ul>

   
```

    <ul>
        <li>yaf</li>
        <li>php</li>
    </ul>

       

</div>

# See Also

Yaf_Controller_Abstract::render, Yaf_Dispatcher::autoRender
