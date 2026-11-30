<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/setscriptpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::setScriptPath

Set the template directory

# Description

    Yaf_View_Simple Yaf_View_Simple::setScriptPath(string $template_dir)

Sets the directory in which templates are looked up.

# Parameters

`template_dir`  
The directory where the template scripts are stored.

# Return Values

Returns the view instance, or `false` if `template_dir` is not an absolute path.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::setScriptPath example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        /* render templates from another directory */
        $this->getView()->setScriptPath(APPLICATION_PATH . "/modules/admin/views");

        $this->getView()->display("dashboard/index.phtml");

        return false; // we rendered ourselves, skip auto-rendering
    }
}
?>

   
```

</div>

# See Also

Yaf_View_Simple::getScriptPath
