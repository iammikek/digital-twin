<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_action_abstract/getcontroller.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Action_Abstract::getController

Retrieve controller object

# Description

    Yaf_Controller_Abstract Yaf_Action_Abstract::getController()

Retrieves the controller that owns this action.

# Parameters

# Return Values

A `Yaf_Controller_Abstract` instance, or `null` if no controller is available.

# Examples

<div class="example">

<div class="title">

Yaf_Action_Abstract::getController example

</div>

```
<?php
class ListAction extends Yaf_Action_Abstract
{
    public function execute() {
        // the controller that owns this action
        $controller = $this->getController();
        var_dump($controller instanceof Yaf_Controller_Abstract);

        // e.g. to reach its view engine
        $controller->getView()->assign("products", array("yaf", "php"));
    }
}
?>

   
```

    bool(true)

       

</div>

# See Also

Yaf_Action_Abstract::getControllerName, `Yaf_Controller_Abstract`
