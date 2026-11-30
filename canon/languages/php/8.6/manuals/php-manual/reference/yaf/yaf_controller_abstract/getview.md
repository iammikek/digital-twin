<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getview.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getView

Retrieve the view engine

# Description

    Yaf_View_Interface Yaf_Controller_Abstract::getView()

Returns the view engine bound to this controller.

# Parameters

# Return Values

A `Yaf_View_Interface` instance, or `null` if no view engine is available.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getView example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        $view = $this->getView();

        // export $products to the template product/index.phtml
        $view->assign("products", array("yaf", "php"));
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::initView, `Yaf_View_Interface`
