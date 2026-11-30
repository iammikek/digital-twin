<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_loader/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Loader::\_\_construct

The constructor is private

# Description

private

Yaf_Loader::\_\_construct

Constructs a new loader. The constructor is private; `Yaf_Loader` is a singleton. Use Yaf_Loader::getInstance to obtain the instance.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Obtaining the `Yaf_Loader` singleton

</div>

```
<?php
$app = new Yaf_Application(__DIR__ . "/conf/application.ini");

/* the constructor is private; use getInstance() instead */
$loader = Yaf_Loader::getInstance();
var_dump($loader instanceof Yaf_Loader);

/* instantiating directly raises an Error */
try {
    $loader = new Yaf_Loader();
} catch (Error $e) {
    echo $e->getMessage(), PHP_EOL;
}
?>

   
```

    bool(true)
    Call to private Yaf_Loader::__construct() from global scope

       

</div>

# See Also

Yaf_Loader::getInstance
