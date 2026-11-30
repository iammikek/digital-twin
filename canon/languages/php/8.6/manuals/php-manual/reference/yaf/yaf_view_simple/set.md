<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::\_\_set

Assign a variable via property write

# Description

    void Yaf_View_Simple::__set(string $name, mixed $value)

Assigns a variable to the view. This method is called when writing to a property of a view object, and behaves the same as Yaf_View_Simple::assign.

# Parameters

`name`  
The name under which the variable becomes available to the template.

`value`  
The value to assign.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::\_\_set example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $this->getView()->foo = "bar"; // same as assign("foo", "bar");
    }
}
?>

   
```

</div>

# See Also

Yaf_View_Simple::assign

Yaf_View_Simple::get
