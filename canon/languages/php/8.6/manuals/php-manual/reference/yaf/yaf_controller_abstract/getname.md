<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getName

Get controller name

# Description

    string Yaf_Controller_Abstract::getName()

Returns the name of the controller.

# Parameters

# Return Values

The controller name as a `string`, or `null` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getName example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        // the controller name, without the "Controller" suffix
        var_dump($this->getName());
    }
}
?>

   
```

    string(7) "Product"

       

</div>

# See Also

Yaf_Controller_Abstract::getModuleName, Yaf_Request_Abstract::getControllerName
