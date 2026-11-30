<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/assignref.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::assignRef

Alias of Yaf_View_Simple::assign

# Description

    bool Yaf_View_Simple::assignRef(string $name, mixed $value)

Assigns a variable to the view by reference. Unlike Yaf_View_Simple::assign, the value is passed by reference, so later changes to the caller's variable become visible to the template.

# Parameters

`name`  
The name under which the variable becomes available to the template.

`value`  
The value to assign.

# Return Values

Returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::assignRef example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $value = "bar";
        $this->getView()->assignRef("foo", $value);

        /* later changes to $value are visible in the template,
         * because the variable was assigned by reference */
        $value = "changed";

        //prevent the auto-render
        Yaf_Dispatcher::getInstance()->autoRender(false);
    }
}
?>

   
```

</div>

<div class="example">

<div class="title">

Template example

</div>

```
<html>
 <head>
  <title><?php echo $foo; ?></title>
 </head>
 <body>
 </body>
</html>

   
```

    /* accessing the index controller will result: */
    changed

       

</div>

# See Also

Yaf_View_Simple::assign

Yaf_View_Simple::clear

Yaf_View_Simple::get
