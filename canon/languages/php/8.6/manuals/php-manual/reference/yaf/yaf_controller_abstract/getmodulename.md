<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_controller_abstract/getmodulename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Controller_Abstract::getModuleName

Get module name

# Description

    string Yaf_Controller_Abstract::getModuleName()

Returns the name of the module the controller belongs to.

# Parameters

# Return Values

The module name as a `string`, or `null` if it is not set.

# Examples

<div class="example">

<div class="title">

Yaf_Controller_Abstract::getModuleName example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction() {
        // assuming the request was dispatched to the
        // default "Index" module
        var_dump($this->getModuleName());
    }
}
?>

   
```

    string(5) "Index"

       

</div>

# See Also

Yaf_Controller_Abstract::getName, Yaf_Request_Abstract::getModuleName
