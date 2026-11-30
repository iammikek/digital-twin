<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::init

Controller initializer

# Description

    void Yaf_Controller_Abstract::init()

Yaf_Controller_Abstract::\_\_construct is not meant to be overridden with custom logic, so Yaf_Controller_Abstract::init is provided as the userland initialization hook. If it is defined in a controller, it is called right after the controller object is instantiated.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::init example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    // init() is called right after the controller is instantiated,
    // before any action is dispatched
    public function init() {
        $this->getView()->assign("sitename", "Yaf Tutorial");
    }

    public function indexAction() {
        // ...
    }
}
?>

   
```

</div>

# See Also

Yaf_Controller_Abstract::\_\_construct
