<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/initview.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::initView

Initialize view and return it

# Description

    Yaf_View_Interface Yaf_Dispatcher::initView(string $templates_dir, [array $options = null])

Initialize and return a `Yaf_View_Simple` instance bound to the dispatcher, using the given template directory.

# Parameters

`templates_dir`  
The directory that holds the view templates.

`options`  
Options passed to the view engine, see Yaf_View_Simple::\_\_construct.

# Return Values

A `Yaf_View_Interface` instance on success, or `false` / `null` on failure.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::initView example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

$view = Yaf_Dispatcher::getInstance()->initView(
    dirname(__FILE__) . "/application/views",
    array("tpl_suffix" => ".html")
);

$view->assign("title", "Home");
?>

   
```

</div>

# See Also

Yaf_Dispatcher::setView, `Yaf_View_Simple`
