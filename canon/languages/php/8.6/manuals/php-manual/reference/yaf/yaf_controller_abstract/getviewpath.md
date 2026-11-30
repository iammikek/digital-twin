<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getviewpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getViewpath

Get the view path

# Description

    string Yaf_Controller_Abstract::getViewpath()

Returns the template directory used by the view engine bound to this controller.

# Parameters

# Return Values

The view template directory as a `string`.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getViewpath example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        // the template directory used by the view engine,
        // e.g. "/var/www/html/application/views"
        var_dump($this->getViewpath());
    }
}
?>

   
```

    string(31) "/var/www/html/application/views"

       

</div>

# See Also

Yaf_Controller_Abstract::setViewpath, Yaf_Controller_Abstract::initView
