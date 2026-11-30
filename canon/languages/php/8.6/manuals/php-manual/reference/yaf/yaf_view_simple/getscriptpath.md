<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_simple/getscriptpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Simple::getScriptPath

Get the template directory

# Description

    string Yaf_View_Simple::getScriptPath()

Gets the directory in which templates are looked up.

# Parameters

# Return Values

The template directory as a string, or `null` if it has not been set yet.

# Examples

<div class="example">

<div class="title">

Yaf_View_Simple::getScriptPath example

</div>

```
<?php
class IndexController extends Yaf_Controller_Abstract
{
    public function indexAction()
    {
        /* the directory in which templates are looked up,
         * usually application.view.directory */
        echo $this->getView()->getScriptPath();
    }
}
?>

   
```

    /var/www/html/application/views
       

</div>

# See Also

Yaf_View_Simple::setScriptPath
