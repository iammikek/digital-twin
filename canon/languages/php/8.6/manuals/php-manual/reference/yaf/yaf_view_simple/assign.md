<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/assign.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::assign

Assign a variable to the view

# Description

    bool Yaf_View_Simple::assign(mixed $name, [mixed $value = NULL])

Assigns a variable to the view. Assigned variables are available to the template under their names. When called with a single array argument, every key/value pair is assigned, with the keys becoming the variable names.

# Parameters

`name`  
The name under which the variable becomes available to the template, or an array of variables to assign.

`value`  
The value to assign.

# Return Values

Returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::assign example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        $this->getView()->assign("foo", "bar");
        $this->_view->assign(array("key" => "value", "name" => "value"));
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
  <?php
    foreach ($this->_tpl_vars as $name => $value) {
        echo $$name; // or echo $this->_tpl_vars[$name];
    }
  ?>
 </body>
</html>

   
```

</div>

# See Also

Yaf_View_Simple::assignRef

Yaf_View_Simple::clear

Yaf_View_Simple::get
