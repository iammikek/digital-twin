<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/initview.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::initView

Initialize the view and return it

# Description

    Yaf_View_Interface Yaf_Controller_Abstract::initView([array $options])

Returns the view engine bound to this controller. The view engine is initialized by the `Yaf_Dispatcher` during dispatching, using the template path set for the current controller.

# Parameters

`options`  
Options passed to the view engine, see Yaf_View_Simple::\_\_construct.

# Return Values

A `Yaf_View_Interface` instance on success, or `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::initView example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        // fetch the view engine bound to this controller, initialized
        // with its template path, e.g. application/views/;
        // options would be forwarded to the view engine, see
        // Yaf_View_Simple::__construct()
        $view = $this->initView();
        $view->assign("products", array("yaf", "php"));
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::getView, `Yaf_View_Interface`
