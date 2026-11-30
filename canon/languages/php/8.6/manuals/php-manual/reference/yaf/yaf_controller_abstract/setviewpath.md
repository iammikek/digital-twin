<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/setviewpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::setViewpath

Set the view path

# Description

    bool Yaf_Controller_Abstract::setViewpath(string $view_directory)

Sets the template directory of the view engine bound to this controller.

# Parameters

`view_directory`  
The directory that holds the view templates.

# Return Values

Returns `true` on success, or `false` / `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::setViewpath example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function init() {
        // from now on templates of this controller are looked up
        // under application/themes/dark/views/
        $this->setViewpath(APPLICATION_PATH . "/themes/dark/views");
    }

    public function indexAction() {
        // renders application/themes/dark/views/product/index.phtml
        $this->display("product/index.phtml");
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::getViewpath
