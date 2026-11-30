<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/clear.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::clear

Remove an assigned variable

# Description

    bool Yaf_View_Simple::clear([string $name = NULL])

Removes an assigned variable from the view. When called without an argument, all assigned variables are removed.

# Parameters

`name`  
The name of the variable to remove, or omitted/`null` to remove all assigned variables.

# Return Values

Returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::clear example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $this->getView()->clear("foo")->clear("bar"); // clear "foo" and "bar"
        $this->_view->clear(); // clear all assigned variables
    }
}
?>

   
```

</div>

# See Also

Yaf_View_Simple::assign

Yaf_View_Simple::get
