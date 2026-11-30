<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_view_interface/getscriptpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_View_Interface::getScriptPath

Get the template directory

# Description

    string Yaf_View_Interface::getScriptPath()

Gets the directory in which templates are looked up.

# Parameters

# Return Values

The template directory as a string, or `null` if it has not been set yet.

# Examples

<div class="example">

<div class="title">

Yaf_View_Interface::getScriptPath example

</div>

```
<?php
class MyView implements Yaf_View_Interface
{
    private $tpl_dir;
    private $vars = array();

    public function __construct($template_dir, $options = null)
    {
        $this->tpl_dir = $template_dir;
    }

    public function assign($name, $value = null)
    {
        $this->vars[$name] = $value;
        return true;
    }

    public function display($tpl, $tpl_vars = null)
    {
        echo $this->render($tpl, $tpl_vars);
        return true;
    }

    public function render($tpl, $tpl_vars = null)
    {
        extract($this->vars);
        if ($tpl_vars !== null) {
            extract($tpl_vars);
        }
        ob_start();
        include $this->tpl_dir . "/" . $tpl;
        return ob_get_clean();
    }

    public function setScriptPath($template_dir)
    {
        $this->tpl_dir = $template_dir;
        return $this;
    }

    public function getScriptPath()
    {
        return $this->tpl_dir;
    }
}

/* plug the custom view engine into the dispatcher in the bootstrap */
class Bootstrap extends Yaf_Bootstrap_Abstract
{
    public function _initView(Yaf_Dispatcher $dispatcher)
    {
        $dispatcher->setView(new MyView(APPLICATION_PATH . "/views"));
    }
}
?>

   
```

</div>

# See Also

Yaf_View_Interface::setScriptPath

Yaf_View_Interface::render

Yaf_View_Interface::display
