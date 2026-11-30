<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_application/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Application::execute

Execute a callback

# Description

    mixed Yaf_Application::execute(callable $callback, mixed $args)

Execute a callback. This method is typically used to run Yaf in a cron job or other CLI script, so that the script can reuse the autoloader and the bootstrap mechanism.

# Parameters

`callback`  
A valid callback to execute.

`args`  
Optional parameters passed to the callback.

# Return Values

Returns whatever the callback returns, or `false` if calling the callback failed.

# Examples

<div class="example">

<div class="title">

`Yaf_Application::execute` example

</div>

```
<?php
function main($argc, $argv) {
    var_dump($argc);
    var_dump($argv);
}

$config = array(
    "application" => array(
        "directory" => realpath(dirname(__FILE__)) . "/application",
    ),
);

/** Yaf_Application */
$application = new Yaf_Application($config);
$application->execute("main", $argc, $argv);
?>

   
```

    int(2)
    array(2) {
      [0]=>
      string(11) "execute.php"
      [1]=>
      string(3) "arg"
    }

       

</div>

# See Also

Yaf_Application::bootstrap
