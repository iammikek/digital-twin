<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/render.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::render

Render a template

# Description

    string Yaf_View_Simple::render(string $tpl, [array $vars = NULL])

Renders a template and returns the result as a string. The template is included as a plain PHP script, so any PHP code in it is executed, and assigned variables are available under their names.

> [!NOTE]
> Unlike Yaf_View_Simple::display, the result is returned instead of being appended to the `Yaf_Response_Abstract` body.

# Parameters

`tpl`  
The path to the template, relative to the template directory set by Yaf_View_Simple::setScriptPath or `application.view.directory`.

`vars`  
Optional variables to assign for this render; they override assigned variables with the same name.

# Return Values

The rendered result as a string, or `false` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::render example

</div>

```
<?php
class ProductController extends Yaf_Controller_Abstract
{
    public function detailAction()
    {
        /* render the template and post-process the result */
        $html = $this->getView()->render("product/detail.phtml", array(
            "name"  => "Yaf in Action",
            "price" => "29.90",
        ));

        $this->getResponse()->setBody($html);
        return false; // skip auto-rendering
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
<h1><?php echo $name; ?></h1>
<p>Price: <?php echo $price; ?> EUR</p>

   
```

    <h1>Yaf in Action</h1>
    <p>Price: 29.90 EUR</p>
       

</div>

# See Also

Yaf_View_Simple::display

Yaf_View_Simple::eval

Yaf_View_Simple::assign
