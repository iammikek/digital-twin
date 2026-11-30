<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_action_abstract/getcontrollername.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Action_Abstract::getControllerName

Get controller name

# Description

    string Yaf_Action_Abstract::getControllerName()

Returns the name of the controller that owns this action.

# Parameters

# Return Values

The controller name as a `string`, or `null` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Action_Abstract::getControllerName example

</div>

```
<?php
class ListAction extends Yaf_Action_Abstract
{
    public function execute() {
        // the name of the controller that owns this action,
        // e.g. "Product" for a ProductController
        var_dump($this->getControllerName());
    }
}
?>

   
```

    string(7) "Product"

       

</div>

# See Also

Yaf_Action_Abstract::getController, Yaf_Controller_Abstract::getName
