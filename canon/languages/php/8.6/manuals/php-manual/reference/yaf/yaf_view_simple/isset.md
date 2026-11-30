<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/isset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::\_\_isset

Check whether a variable is assigned

# Description

    bool Yaf_View_Simple::__isset(string $name)

Checks whether a variable is assigned to the view. This method is called when `isset()` is used on a view object.

# Parameters

`name`  
The name of the variable to check.

# Return Values

Returns `true` if a variable is assigned under `name`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::\_\_isset example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $view = $this->getView();
        $view->assign("title", "Welcome");

        var_dump(isset($view->title));
        var_dump(isset($view->unknown));
    }
}
?>

   
```

    bool(true)
    bool(false)
       

</div>

# See Also

Yaf_View_Simple::assign

Yaf_View_Simple::get

Yaf_View_Simple::clear
