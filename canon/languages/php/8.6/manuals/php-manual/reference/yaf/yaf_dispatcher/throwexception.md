<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_dispatcher/throwexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Dispatcher::throwException

Switch on/off exception throwing

# Description

    Yaf_Dispatcher Yaf_Dispatcher::throwException([bool $flag = null])

Switch on/off exception throwing when an unexpected error occurs. When this is on, Yaf throws exceptions instead of triggering catchable errors.

You can also use [application.dispatcher.throwException](#configuration.yaf.dispatcher.throwexception) to achieve the same purpose.

# Parameters

`flag`  
Whether Yaf should throw exceptions on errors.

> [!NOTE]
> Since Yaf 2.2.0, if this parameter is not given, the current state is returned instead.

# Return Values

Returns the `Yaf_Dispatcher` object itself when `flag` is given, or a `bool` indicating whether exception throwing is enabled when it is not.

# Examples

<div class="example">

<div class="title">

`Yaf_Dispatcher::throwException` example

</div>

```
<?php
$config = array(
    'application' => array(
        'directory' => dirname(__FILE__),
    ),
);
$app = new Yaf_Application($config);

$app->getDispatcher()->throwException(true);

try {
    $app->run();
} catch (Yaf_Exception $e) {
    var_dump($e->getMessage());
}
?>

   
```

    string(59) "Could not find controller script /tmp/controllers/Index.php"

       

</div>

<div class="example">

<div class="title">

`Yaf_Dispatcher::throwException` example

</div>

```
<?php
$config = array(
    'application' => array(
        'directory' => dirname(__FILE__),
    ),
);
$app = new Yaf_Application($config);

$app->getDispatcher()->throwException(false);

$app->run();
?>

   
```

    PHP Catchable fatal error:  Yaf_Application::run(): Could not find controller script /tmp/controllers/Index.php in /tmp/1.php on line 12

       

</div>

# See Also

Yaf_Dispatcher::catchException, Yaf_Exception
