<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_request_abstract/iscli.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Request_Abstract::isCli

Determine if the request is a CLI request

# Description

    bool Yaf_Request_Abstract::isCli()

Checks whether the request was sent with the CLI method.

# Parameters

# Return Values

Returns `true` if the request was made on the command line, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Request_Abstract::isCli example

</div>

```
<?php
// cron.php, executed with "php cron.php" from a crontab
$request = new Yaf_Request_Simple("CLI", "Index", "Cron", "Cleanup");

var_dump($request->isCli());
?>
   
```

    bool(true)

       

</div>

# See Also

Yaf_Request_Abstract::isGet

Yaf_Request_Abstract::isPost

Yaf_Request_Abstract::isPut

Yaf_Request_Abstract::isHead

Yaf_Request_Abstract::isOptions

Yaf_Request_Abstract::isDelete

Yaf_Request_Abstract::isPatch

Yaf_Request_Abstract::isXmlHttpRequest
