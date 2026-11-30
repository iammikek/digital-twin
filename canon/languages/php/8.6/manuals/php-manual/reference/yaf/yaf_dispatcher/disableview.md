<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/disableview.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::disableView

Disable view rendering

# Description

    Yaf_Dispatcher Yaf_Dispatcher::disableView()

Turn off view rendering. This is typically used for actions that generate their own output, such as actions returning JSON data.

# Parameters

# Return Values

Returns the `Yaf_Dispatcher` object itself on success, or `null` if the application is not initialized.

# Examples

<div class="example">

<div class="title">

Yaf_Dispatcher::disableView example

</div>

```
<?php
$app = new Yaf_Application(dirname(__FILE__) . "/conf/application.ini");

// Turn off view rendering globally, every action is expected to produce
// its output itself (e.g. a JSON API service).
Yaf_Dispatcher::getInstance()->disableView();

$app->run();
?>

   
```

</div>

# See Also

Yaf_Dispatcher::enableView, Yaf_Dispatcher::autoRender
